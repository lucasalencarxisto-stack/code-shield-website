"""Offline smoke tests: real Chromium, fake form data, no external submissions.
Requires Python playwright and Chromium (CHROMIUM env may override executable).
Run after npm run build.
"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from urllib.parse import urlsplit, parse_qs
import os
from playwright.sync_api import sync_playwright

dist = Path(__file__).resolve().parents[1] / "smoggy-star" / "dist"
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=dist))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"), args=["--no-sandbox"])
        for width in (320, 768, 1440):
            context = browser.new_context(viewport={"width": width, "height": 850}, reduced_motion="reduce")
            requests = []
            def intercept(route):
                if route.request.url.startswith(base + "/"):
                    route.continue_()
                else:
                    requests.append(route.request.url)
                    route.abort()
            context.route("**/*", intercept)
            page = context.new_page()
            page.goto(base + "/")
            page.get_by_role("link", name="Solicitar orçamento").first.click()
            page.locator("#quote-form").wait_for()
            assert page.url.endswith("/contato/#orcamento")
            page.get_by_role("button", name="Preparar mensagem").click()
            assert not any("wa.me/" in url for url in requests)
            page.locator("#quote-name").fill("Teste Alpha")
            page.locator("#quote-company").fill("Empresa fictícia")
            page.locator("#quote-service").select_option(label="QA & Testing")
            page.locator("#quote-description").fill("<script>alert(1)</script> & projeto fictício")
            page.get_by_role("button", name="Preparar mensagem").click(no_wait_after=True)
            page.wait_for_timeout(400)
            urls = [url for url in requests if url.startswith("https://wa.me/5513996887824?")]
            assert urls, "WhatsApp briefing URL missing"
            message = parse_qs(urlsplit(urls[-1]).query)["text"][0]
            assert "Teste Alpha" in message and "<script>alert(1)</script> & projeto fictício" in message
            assert len(parse_qs(urlsplit(urls[-1]).query)) == 1
            page.goto(base + "/faq/")
            assert page.locator("details").count() == 8
            item = page.locator("details").nth(1)
            item.locator("summary").focus()
            page.keyboard.press("Enter")
            assert item.get_attribute("open") is not None
            page.keyboard.press("Enter")
            assert item.get_attribute("open") is None
            page.get_by_role("button", name="Abrir menu").click()
            assert page.get_by_role("navigation", name="Navegação principal").is_visible()
            page.keyboard.press("Escape")
            assert page.get_by_role("button", name="Abrir menu").get_attribute("aria-expanded") == "false"
            for path in ("/", "/faq/", "/contato/", "/privacidade/"):
                page.goto(base + path)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, path)
            context.close()
            print(f"PASS: {width}px — FAQ teclado, menu, formulário, links e layout")
        browser.close()
finally:
    server.shutdown()
