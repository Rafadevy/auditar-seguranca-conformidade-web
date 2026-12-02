# Perfis de auditoria
Perfis são cumulativos e orientam busca; não substituem o checklist. Classifique todos os IDs e justifique NA.

| Perfil | Onde procurar evidência | Controles críticos candidatos |
|---|---|---|
| Site institucional | páginas, formulários, headers, analytics | 1.9, 1.15, 1.16, 2.3, 2.9 |
| SaaS autenticado | middleware, handlers, serviços, sessões, banco | 1.2, 1.3, 1.5, 1.7–1.10, 1.16, 1.27, 6.1 |
| API | rotas, gateways, esquemas, autorização, quotas | 1.7–1.10, 1.16, 1.18, 1.28 |
| Multi-tenant | políticas de banco, filtros, storage, caches, jobs | 1.7, 1.8, 1.27 |
| Pagamentos | backend, estados, integrações, webhooks, preços | 1.20, 3.2–3.5, 3.16 |
| IA | endpoints, ferramentas, logs, provedores, quotas | 1.9, 1.18, 1.32, 2.3, 2.15 |
| Aplicativo em loja | fluxo de conta, políticas e distribuição | 2.13, 3.15 |

## Pistas por stack
- Next.js/React: rotas e server actions, middleware, variáveis públicas, componentes e formulários. Não confunda ocultar botão com autorização.
- Node/API: handlers, schemas, serviços, dependências e configuração de sessão.
- Supabase/Firebase: políticas RLS ou regras de acesso, funções, chaves de serviço e storage. Configuração local não prova implantação.
- Infra/CI: manifests, pipelines, IaC, permissões e evidências fornecidas pelo operador.

Para cada candidato, confirme aplicabilidade; amplie a lista quando houver dados sensíveis ou fluxos essenciais. Nunca deduza segurança pela escolha da stack.
