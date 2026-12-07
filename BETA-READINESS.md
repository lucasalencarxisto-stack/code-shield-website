# Code Shield — prontidão para Beta

## Escopo
Este PR altera somente o site institucional. O escritório continua com o rótulo Alpha e seu servidor, autenticação, permissões, contas e dados permanecem inalterados. Não publicar o Beta antes da aprovação do responsável.

## Validações do site
- [x] Build Astro estático (14 rotas).
- [x] Verificação de links, assets e âncoras (485 referências, zero erros).
- [x] Audit das dependências de produção: Astro e Undici atualizados pelo npm audit fix sem --force, zero vulnerabilidades reportadas naquela execução.
- [x] Smoke test local Chromium em 320, 768 e 1440 px: FAQ por teclado, menu, formulário e layout sem overflow horizontal. Dados fictícios e requisições externas bloqueadas. Um BrokenPipe do servidor local ao fechar a conexão não impediu a execução (exit 0).
- [ ] Revisar visual e textos em Chrome/Edge e celular.
- [ ] Confirmar o aviso de privacidade com o inventário real de hospedagem, logs, retenção, identidade jurídica do controlador e tratamento no escritório. Não representa certificação de conformidade.

## Alpha do escritório (contas fictícias, ambiente autorizado)
| ID | Teste | Critério de aprovação |
| --- | --- | --- |
| A01 | Recepção e cadastro | Fluxo compreensível, validação e mensagens de erro |
| A02 | Login/logout | Sessão inicia e termina corretamente |
| A03 | Navegação | Andares, controles, retorno, teclado e mobile |
| A04 | Comunicação | Chat/reunião e permissões de câmera/microfone por escolha do usuário |
| A05 | Recuperação | Reconexão após perda de rede sem perda indevida de dados |
| A06 | UX | Coletar observações dos usuários Alpha, severidade e passos de reprodução |

## Segurança (staging autorizado, não usar dados reais)
| ID | Teste | Critério de aprovação |
| --- | --- | --- |
| S01 | Autenticação e expiração | Controles no servidor, sessão invalidada no logout |
| S02 | Autorização por papel e andar | Visitantes não acessam áreas restritas por URL/API |
| S03 | Isolamento | Contas fictícias não acessam registros umas das outras |
| S04 | Validação de entrada | Entradas são validadas no servidor e renderizadas sem execução de código |
| S05 | Rate limits e logs | Ações sensíveis protegidas; logs não expõem credenciais |
| S06 | Transporte e incorporação | HTTPS e política frame-ancestors restrita às origens autorizadas |
| S07 | Credenciais | Sem segredos em código de cliente, repositório ou logs |
| S08 | Backup/rollback | Restauração validada; plano de reversão documentado |
| S09 | Privacidade | Inventário de cadastro, chat, mídia, armazenamento e retenção; aviso validado |

Não executar testes de carga, tentativas destrutivas ou exploração contra produção. Registrar resultado, ambiente, evidência redigida e severidade para cada caso. Corrigir bloqueadores e repetir casos afetados e regressões.

## Gate de lançamento (09/12/2026, sujeito à aprovação)
- [ ] Todos os casos Alpha críticos executados por usuários reais.
- [ ] Todos os controles de segurança essenciais validados no servidor do escritório.
- [ ] Sem bugs bloqueadores ou riscos altos/críticos abertos.
- [ ] Aviso de privacidade validado com os fluxos reais.
- [ ] Artefato de release e rollback prontos; aprovação explícita do responsável.
- [ ] Alterar selo Alpha e FAQ para Beta apenas após aprovação, publicar e verificar o deploy.
