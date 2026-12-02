# Exemplo prático — pré-auditoria do ValidaPro, 02/12/2026

> Projeto fictício criado para testes. A decisão de liberação é hipotética; as evidências referem-se ao código local, sem incidentes ou operação real avaliados. Consulte a [descrição do exercício](README.md).

**NÃO LIBERAR esta revisão para produção.** Há caminhos que podem confirmar a exclusão de documentos e a atualização de uma assinatura mesmo quando a operação principal falha. O OCR também pode apresentar uma validade que não foi encontrada no documento. São conclusões de leitura de código, não relatos de incidentes.

**Escopo:** revisão local autorizada pelo solicitante, HEAD `7d3d059f0b6516e45c8e90f31ed196cf56c3f5f8`, árvore rastreada sem alterações reportadas. SaaS web B2B, API multiempresa, faturamento e processamento documental. Navegador → Next.js (38 handlers de rota inventariados) → Prisma/PostgreSQL; Redis/BullMQ e worker; documentos em disco/S3, OCR opcional, alertas por e-mail/webhook, Stripe e telemetria opcional. Dados: contas, CPF, documentos ocupacionais, eventos de acesso e assinaturas. Amostra dirigida a login/recuperação, upload/leitura/OCR, direitos do titular, planos/webhook, páginas públicas, configurações e operação. Não é revisão de todas as linhas ou de todas as rotas.

**Limites:** sem execução do alvo, acesso a uploads, leitura de `.env`, consulta de dados, testes de rede, verificação de produção, painel Stripe, nuvem, contratos assinados ou evidência de incidentes. Sem auditoria anterior fornecida para comparação. O checklist de pentest do projeto é planejamento. Nenhum bloqueio externo confirmado. Cobertura suficiente para a meta amostral, insuficiente para atestar produção. A decisão final é humana.

**Resultado:** 65/96 controles avaliados (67,71% do checklist inteiro); 65/94 aplicáveis (69,15%). São 15 atendidos na amostra, 47 parciais, 3 ausentes, 29 não verificados e 2 não aplicáveis. Atendimento evidenciado: 15/94 (15,96%). Oito achados P1 e sete P2; nenhum P0 demonstrado. JSON V5 validado pelo script de governança da skill em modo UTF-8. Áreas avaliadas sobre o total: segurança 27/32; privacidade 13/18; comercial 11/16; acessibilidade 5/10; licenças 1/4; operação 8/16. A cobertura global não implica metade de cada área.

## Achados e backlog

Leitura: impacto × probabilidade (1–4); P1 = 8–16, P2 = 4–7, P3 = 1–3. P1 antes de liberar, P2 antes do lançamento ou com aceite formal e prazo; P3 próximo ciclo. Confiança alta no comportamento literal descrito; a ocorrência em produção permanece desconhecida. Os critérios abaixo são evidências a solicitar em reauditoria autorizada.

ID | Componente | Causa | Risco | Correção | Critério de aceite | Responsável
---|---|---|---|---|---|---
A-001 | Infraestrutura | Compose de produção publica banco e cache em todas as interfaces; Redis sem autenticação explícita. | P1 4×2: exposição de dados ou filas se a rede permitir acesso. | Manter serviços na rede privada e restringir clientes. | Manifesto sem publicação ampla e regras efetivas da rede revisadas. | Plataforma
A-002 | Recuperação de conta | Forgot/reset usam chave constante de fallback sem guarda de produção; reset não consome o token. | P1 4×2: alteração indevida de conta sob má configuração ou reutilização de link ainda válido. | Unificar validação de configuração e consumir credencial descartável atomicamente com a troca. | Configuração inválida impede o fluxo; somente uma troca por link mesmo sob concorrência. | Identidade
A-003 | Sessão administrativa | Login por senha emite sessão ADMIN sem segundo fator; logout e reset podem ignorar falha de revogação. | P1 4×2: comprometimento de senha ou falha do banco deixa acesso administrativo sem a proteção esperada. | Exigir MFA administrativo, propagar falhas e implementar invalidação verificável. | Evidência de desafio administrativo e revogação após logout/reset, inclusive em falha parcial. | Identidade
A-004 | Exclusão LGPD | Falha de remoção de arquivo é absorvida; vínculo no banco pode ser apagado e a API retornar sucesso. O log ainda registra nome do titular. | P1 4×2: arquivo pessoal residual sem referência para nova tentativa. | Persistir trabalho de expurgo até confirmação, reconciliar objetos e minimizar identificação no log. | Indisponibilidade do storage deixa operação pendente; repetição conclui sem órfãos, inclusive chaves legadas. | Backend e privacidade
A-005 | OCR | Na falta de correspondência ou data, a API oferece motorista arbitrário e datas calculadas; UI preenche o formulário. | P1 4×3: operador pode salvar vencimento incorreto e perder alerta documental. | Retornar valores desconhecidos como nulos e exigir seleção/data explícitas. | Documento sem data ou correspondência deixa campos vazios e impede gravação incompleta. | Produto e backend
A-006 | Faturamento | Evento assinado perde seu identificador no despacho; erro de persistência é suprimido antes do reconhecimento ao Stripe. | P1 3×3: plano pode divergir da assinatura paga após falha transitória. | Registrar evento e alteração duravelmente, responder sucesso só após confirmação; reconciliar eventos repetidos ou atrasados. | Falha no banco permite redelivery; repetição e entrega fora de ordem convergem para a assinatura vigente. | Billing
A-007 | Aviso de privacidade | Texto público modelo restringe compartilhamento a mensageria; DPA e adaptadores contemplam storage e OCR externos. | P1 4×2: envio condicional de documentos de saúde sem transparência correspondente. | Mapear papéis por finalidade, provedores habilitados, dados, bases e prazos; revisar aviso e DPA juntos. | Matriz assinada pelo DPO e versão pública coerente com configuração, incluindo cookies e telemetria. | DPO e produto
A-008 | Contratação | Termos modelo remetem a proposta; troca de assinatura existente pode gerar pró-rata sem prévia discriminada na tela. | P2 2×3: decisão financeira com condições incompletas. | Informar efeito e valor antes de confirmar; publicar condições, identificação, cancelamento, direitos de uso e reembolso. | Revisão conjunta das telas e contrato, com simulação documental de primeira compra, troca e cancelamento. | Produto e jurídico
A-009 | Publicidade | Tela de login promete ausência de multa; a função descrita nos termos é monitorar vencimentos e reduzir risco. | P2 2×3: expectativa comercial que o serviço não controla. | Qualificar a promessa e documentar fontes das métricas comerciais. | Texto aprovado sem garantia absoluta e evidência datada para números divulgados. | Comercial
A-010 | Formulários | Rótulos de cadastro e perfil são irmãos dos campos sem associação explícita; login usa associação correta. | P2 2×3: dificuldade para identificar campos essenciais com leitor de tela. | Associar rótulos, campos e mensagens. | Cada campo tem nome acessível e erro anunciado na jornada cadastro/perfil. | Frontend
A-011 | Diagnóstico | Health público retorna estado dos serviços, fila e mensagem de exceção; checkout também devolve mensagem interna. | P2 2×3: detalhes operacionais ou de fornecedor chegam ao cliente. | Separar liveness público de diagnóstico restrito e sanitizar erros. | Falhas retornam código estável e correlação; detalhes só em canal autorizado. | Plataforma e backend
A-012 | Recuperação operacional | Script de backup que exige DATABASE_URL está montado como inicialização do Postgres, cujo ambiente no Compose não fornece essa variável. | P1 3×3: primeira inicialização em volume novo pode falhar; inicialização tampouco agenda cópias. | Remover hook de inicialização, agendar backup independente e validar restauração. | Inicialização limpa, evidência datada de backup e restauração de banco e documentos, tempos e perdas medidos. | Plataforma
A-013 | Contenção de abuso | Falha do Redis transforma limites compartilhados em limites por processo; limite por conta no login só é aplicado depois de conferir a senha incorreta. | P2 3×2: proteção e custo por tentativa variam por réplica. | Definir modo degradado limitado e orçamento por empresa para OCR. | Evidência de limite agregado e orçamento sob indisponibilidade de Redis. | Backend e plataforma
A-014 | Cadeia de fornecimento | Build respeita lockfile, porém usa imagem por tag mutável. Inventário parcial de licenças, sem decisão de compatibilidade abrangente no material. | P2 2×2: build ou obrigações de distribuição não reproduzíveis. | Fixar digest, inventariar licenças e revisar avisos/distribuição e advisories. | SBOM e parecer sobre exceções vinculados ao digest da versão. | Engenharia de release
A-015 | Continuidade e incidentes | Runbook contém procedimentos, mas não discrimina objetivos de recuperação por serviço nem critérios completos de notificação de dados pessoais. | P2 3×2: decisões críticas sem prazo ou titular claramente determinado. | Definir RTO/RPO, escalonamento com DPO, suplentes e contingência por dependência. | Exercício documentado com recuperação medida e decisão registrada sobre comunicação. | Operações e DPO

## Matriz integral

A = atendido na amostra delimitada; P = parcial; U = ausente na superfície indicada; V = não verificado; N = não aplicável. A/P/U têm evidência observada no checkout, confiança média pela amostragem, salvo comportamento pontual diretamente demonstrado. V tem evidência pendente e confiança baixa. N se refere somente à distribuição web inventariada. Caminhos `api/...` e páginas são relativos a `src/app/`; bibliotecas a `src/lib/`. As limitações de cada V indicam qual evidência solicitar. Prioridade: controles críticos antes da liberação; demais no próximo ciclo. Responsáveis por lacunas: segurança/plataforma (1 e 6), DPO (2), produto/jurídico (3 e 5), frontend (4).

ID | Estado | Evidência, limite ou documento necessário | Achados
---|---|---|---
1.1 | P | api/auth/login condiciona credencial demonstrativa a modo não produção e falha do banco; forgot/reset admitem segredo padrão sem a mesma guarda. | A-002
1.2 | U | api/auth/login:44–70 verifica senha e emite tokens também para ADMIN sem etapa MFA neste fluxo. | A-003
1.3 | P | Login, forgot e reset usam rateLimitAsync; login:49–60 só verifica contador por conta depois da senha; rate-limit.ts volta à memória local. | A-013
1.4 | P | api/auth/forgot assina JWT de uma hora e responde genericamente; api/auth/reset verifica assinatura e e-mail mas não registra consumo. | A-002
1.5 | P | auth.ts rotaciona refresh e limita access a 15 min; revokeAllForUser ignora erro de banco; logout confirma e limpa cookies mesmo assim. | A-003
1.6 | A | auth.ts buildAuthCookies e clearAuthCookies, usados em login/logout: Path, expiração, HttpOnly, Strict e Secure em produção. | —
1.7 | A | Amostra de leitura de arquivo, exportação e exclusão de motorista: handlers exigem autenticação e permissão antes do acesso ao recurso. | —
1.8 | A | api/documents/file:20–35 valida permissão e empresa do motorista; api/lgpd/delete restringe busca por id e companyId. Escopo: essas operações. | —
1.9 | P | Git atual rastreia .env.example e não .env; verificador em api/auth/reset contém chave constante usada se a variável falhar. Histórico completo e rotação não inspecionados. | A-002
1.10 | P | crypto.ts implementa AES-GCM/HMAC para CPF; api/lgpd/delete conserva nome em atividade após exclusão. Criptografia de volumes e TLS reais pendentes. | A-004
1.11 | P | docker-compose.prod.yml, serviços postgres/redis: portas publicadas sem endereço de bind; firewall externo não observado. | A-001
1.12 | A | scripts/backup.sh usa ./backups por padrão; public/ inventariado contém somente favicon; sem publicação de backups no Compose revisado. | —
1.13 | V | Obter inventário de previews, dados utilizados e regras de ingresso. | —
1.14 | P | middleware.ts PUBLIC_API e api/health retornam checks detalhados e mensagem de exceção no caminho de erro. | A-011
1.15 | V | HSTS na fonte não prova terminação TLS; obter configuração do proxy e certificados. | —
1.16 | V | CSRF visível no middleware e Prisma na amostra; faltou revisão suficiente de sinks de renderização e consultas em todo o fluxo. | —
1.17 | A | auth.ts corsHeaders compara host e protocolo; handlers de documentos aplicam RBAC separado. Escopo: política codificada, não lista real de origens. | —
1.18 | P | api/documents/ocr limita frequência/tamanho antes do provedor; rate-limit.ts degrada para memória; sem orçamento financeiro mostrado pelo fluxo. | A-013
1.19 | A | api/documents/upload:22–40,76–104 confere permissão, tipo, extensão, assinatura, tamanho e empresa; storage.ts grava fora de public; leitura protegida. ACL da nuvem não observada. | —
1.20 | P | api/billing/webhook usa constructEvent sobre corpo original mas não encaminha event.id para deduplicação persistente. | A-006
1.21 | A | next.config.mjs define HSTS, nosniff, framing e referrer; middleware.ts aplica CSP por nonce às páginas no ramo de produção. | —
1.22 | A | alert-sender.ts:57–74 usa safeWebhookPost; ssrf.ts resolve e fixa IP validado na conexão, sem seguir redirecionamento. Escopo: webhook configurável. | —
1.23 | P | api/billing/checkout devolve e.message no erro 500; api/lgpd/delete registra nome do titular no evento de exclusão. | A-011,A-004
1.24 | V | package-lock.json permite inventário; falta evidência de advisories por versão e triagem. | —
1.25 | P | Dockerfile executa como nextjs; serviços internos no docker-compose.prod.yml ampliam fronteira de rede. IAM cloud não fornecido. | A-001
1.26 | P | Checkout valida plano/limite no servidor, mas sincronização de mudança pode ser reconhecida sem persistência. billing-events.ts:32–49. | A-006
1.27 | V | Arquivos e export filtram por empresa; falta rastreio completo de filas, caches e todas as consultas entre tenants. | —
1.28 | A | No signup e upgrade amostrados, Zod valida entrada; papel e companyId vêm do servidor e a atualização escreve campo explícito. | —
1.29 | P | auth.ts restringe algoritmo e expiração; reset usa chave substituta e não exige emissor/destinatário. Tokens próprios; sem alegação sobre OIDC. | A-002
1.30 | A | storage.ts resolveUploadPath e variante legada sanitizam segmentos e verificam raiz; alert-sender.ts rejeita redirects na chamada configurável. | —
1.31 | P | next.config.mjs desativa cache de APIs; api/health ainda entrega diagnóstico excessivo no corpo da resposta pública. | A-011
1.32 | P | OCR retorna dados estruturados sem execução de ferramentas; rota preenche dados faltantes e UI os oferece para salvar. Custo depende do provedor. | A-005,A-013
2.1 | P | privacidade/page.tsx §§1–4 é navegável no código, mas se identifica como modelo e omite OCR do compartilhamento. | A-007
2.2 | P | Aviso §§1–3 e docs/dpa.md §§1–7 descrevem dados e finalidades; não distinguem publicamente papéis por finalidade nem todos os fornecedores. | A-007
2.3 | P | Aviso §2 lista bases em conjunto, sem vincular tratamento dos documentos ocupacionais a hipótese específica; adequação jurídica pendente. | A-007
2.4 | P | api/lgpd/delete persiste o nome na descrição de atividade após apagar o cadastro; propósito de reter identificação não demonstrado no DPA. | A-004
2.5 | A | Aviso §4 dá canal, direitos e prazo; docs/dpa.md §4 mapeia acesso/correção/eliminação e api/lgpd/export aplica escopo. Atendimento real não medido. | —
2.6 | P | api/lgpd/delete e storage.ts deleteUpload ignoram erros de arquivo antes da confirmação de eliminação. | A-004
2.7 | P | docs/dpa.md §7 estipula 30 dias pós-rescisão e ciclo de backup; a remoção de arquivo pode falhar silenciosamente. | A-004
2.8 | P | docs/dpa.md §5 inventaria S3 e OCR, §8 é modelo sem assinatura; inventário público não acompanha as opções implementadas. | A-007
2.9 | P | instrumentation.ts inicializa Sentry condicionalmente; aviso §3 cita somente mensageria, sem explicar telemetria opcional. | A-007
2.10 | U | Aviso §§1–4 não descreve cookies; auth.ts e login efetivamente criam dois cookies de sessão. Não se presume necessidade de banner. | A-007
2.11 | V | Solicitar avaliação de público elegível e tratamento eventual de menores. | —
2.12 | V | Alertas transacionais não demonstram inventário de campanhas ou descadastro; obter fluxos de marketing. | —
2.13 | N | Escopo de distribuição examinado é aplicação Next.js web, sem pacote de loja. | —
2.14 | P | docs/dpa.md §6 e runbook §7 cobrem aviso ao cliente e escalonamento, sem fluxo completo de decisão do DPO. | A-015
2.15 | V | Provedores opcionais identificados; obter região, contrato e avaliação dos fluxos realmente habilitados. | —
2.16 | P | Aviso §3 diz infraestrutura própria e compartilhamento limitado; ocr.ts envia arquivos a provedores externos quando habilitados. | A-007
2.17 | P | docs/dpa.md §§2–5 mapeia fluxos de motoristas; instrumentação e faturamento não estão reconciliados com aviso e papéis. | A-007
2.18 | V | Obter avaliação de risco de documentos ocupacionais, decisão sobre impacto e responsável. | —
3.1 | P | termos/page.tsx descreve objeto e suporte, mas declara que o texto é modelo a substituir antes de produção. | A-008
3.2 | P | configuracoes/page.tsx mostra preço mensal e limite; billing.ts habilita pró-rata na alteração sem discriminação na tela. | A-008
3.3 | P | Preço mensal e gestão de assinatura aparecem em Configurações; termos §3 remete a proposta, sem regra de renovação ou ajuste proporcional. | A-008
3.4 | V | Configurações abre portal Stripe; obter configuração efetiva e condições do fluxo de cancelamento. | —
3.5 | U | Na superfície local de contratação (termos e aba Plano) não há regra de reembolso; proposta e checkout hospedado não fornecidos. | A-008
3.6 | P | Termos identificam marca e suporte; página não identifica pessoa jurídica contratante e dados cadastrais. Aplicabilidade legal a validar. | A-008
3.7 | V | Solicitar inventário de campanhas, patrocínios e canais fora da aplicação. | —
3.8 | V | Login apresenta número de frotas; obter fonte e data antes de concluir autenticidade. | —
3.9 | P | Termos §2 descreve obrigações de uso/upload, sem explicitar direitos de uso do conteúdo e do serviço. | A-008
3.10 | P | documents/upload indica OCR e confiança, mas rotula dado de vencimento substituído pela API como OCR. | A-005
3.11 | P | Botão Assinar na aba Plano aciona checkout; para assinatura existente API pode aplicar alteração sem prévia da pró-rata. | A-008
3.12 | P | billing.ts configura create_prorations; cards de plano mostram preço e limite sem valor proporcional da troca. | A-008
3.13 | V | Sem base independente para verificar origem ou manipulação de avaliações. | —
3.14 | P | login/page.tsx promete ausência de multa; termos §1 descreve redução de risco, sem controle sobre fiscalização. | A-009
3.15 | N | Distribuição analisada via navegador, sem submissão a loja no escopo. | —
3.16 | P | Preço definido no servidor; billing-events.ts:42 suprime erro de atualização antes da resposta 200 do webhook. | A-006
4.1 | A | Na amostra login/termos/aviso, ícones decorativos junto a texto têm aria-hidden; canvas decorativo do shader também. | —
4.2 | V | Obter medições de contraste nos estados normal, foco, erro e desabilitado. | —
4.3 | V | Elementos nativos presentes; falta evidência de ordem e foco nas jornadas completas. | —
4.4 | P | login/page.tsx associa labels; signup/page.tsx:51–55 e configuracoes/page.tsx:367–387 não ligam os rótulos visíveis aos respectivos inputs. | A-010
4.5 | P | Páginas legais usam header/main/h1/h2; nomes acessíveis de campos de senha em Configurações não são fornecidos pelos labels irmãos. | A-010
4.6 | A | documents/upload/page.tsx:212–230 exibe percentuais e orientação escrita além das cores de confiança. Escopo: estados OCR. | —
4.7 | V | Classes responsivas não demonstram reflow/zoom; solicitar evidências em largura reduzida. | —
4.8 | A | shader-background.tsx:301 respeita prefers-reduced-motion; globals.css:283 reduz transições/animações. Amostra: tela de login e shader. | —
4.9 | V | Obter verificação de foco, anúncio e restauração em menus e mensagens dinâmicas. | —
4.10 | V | Confirmar existência de mídia instrucional e alternativas em todos os canais. | —
5.1 | V | LICENSE do lucide-react permite uso com condições; obter proveniência de todos os ativos e fontes. | —
5.2 | V | Aviso acompanha pacote lucide-react instalado; falta examinar avisos efetivamente distribuídos. | —
5.3 | P | package-lock.json contém metadados de licença; pacote de ícones inclui texto ISC/MIT. Sem revisão de compatibilidade apresentada com o inventário. | A-014
5.4 | V | Termos tratam de veracidade, mas faltam registros de proveniência e autorizações. | —
6.1 | P | scripts/backup.sh e restore.sh e runbook §5 existem; Compose monta backup como hook de init, sem variável obrigatória e sem agendamento nessa definição. Nenhuma restauração comprovada. | A-012
6.2 | P | login-audit.ts registra IP, e-mail e agente; api/lgpd/delete retém nome do titular no log. ACL e retenção operacional pendentes. | A-004
6.3 | V | Health checks e Sentry condicional visíveis; pedir destinos, limiares, plantão e prova de entrega de alerta. | —
6.4 | A | docs/runbook.md §§4,7 descreve cenários, on-call, escalação à engenharia, comunicação e revisão pós-incidente. Atendido como plano técnico documental. | —
6.5 | P | docs/dpa.md §6 prevê aviso à controladora; runbook §7 manda comunicar clientes, sem matriz de decisão para incidentes de dados. | A-015
6.6 | V | docs/pentest-checklist.md contém janela em branco e resultados esperados; solicitar relatório datado e revalidação. | —
6.7 | V | Solicitar aprovação de PRs e proteção de branch; commit isolado não comprova processo. | —
6.8 | V | RBAC e usuário de container observados; faltam inventário e revisões de privilégio do ambiente. | —
6.9 | V | Checklist de pentest prevê abrir issues; pedir registros de triagem e acompanhamento reais. | —
6.10 | P | docs/runbook.md §1 inventaria dependências e efeitos de falha; sem atribuição de dono por ativo. | A-015
6.11 | V | Solicitar política e permissões do pipeline efetivo e acesso ao cofre. | —
6.12 | P | Runbook §§4,5,7 orienta recuperação e escalonamento, sem RPO/RTO por serviço e comprovação de exercício. | A-015,A-012
6.13 | P | Runbook §4 trata falha de S3 e e-mail; não cobre contingência de cobrança Stripe presente no backend. | A-015
6.14 | V | Solicitar calendário, responsável, relatórios e seguimento de auditorias periódicas. | —
6.15 | P | Dockerfile usa npm ci com lockfile, mas FROM node:20-alpine não fixa digest. Assinaturas de deploy não verificadas. | A-014
6.16 | V | Solicitar plano de rollback de versão/migração e evidência de revisão ou exercício. | —

## Referências e decisão residual

Referências indicativas da matriz da skill (baseline 01/12/2026, consultada localmente em 02/12/2026). A-001/002/003/006/011/013: [OWASP ASVS 5.0.0](https://asvs.owasp.org/), requisitos técnicos temáticos de configuração, autenticação, sessão, negócio e logs. A-004/007/015: [LGPD, Lei 13.709/2018](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), arts. 6, 9, 15–18, 37 e 46–48 conforme objeto. A-005: controle interno de integridade documental. A-008/009: [CDC, Lei 8.078/1990](https://planalto.gov.br/ccivil_03/leis/l8078compilado.htm), arts. 6, 30, 31 e 37, incidência no B2B a confirmar. A-010: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), 1.3.1, 3.3.2 e 4.1.2. A-012/014/015: [NIST CSF 2.0](https://www.nist.gov/cyberframework), governança, proteção e recuperação; A-014 inclui licença local do pacote Lucide. Fontes externas não verificadas nesta execução; nenhum parecer jurídico ou declaração de conformidade global.

Mesmo após corrigir os P1, o gate precisa de nova evidência: configuração efetiva de rede/identidade, segregação multiempresa incluindo workers, recuperação com arquivos, fornecedores habilitados e condições reais de cobrança. Sem evidência não se fecha achado. Os demais controles V têm pedido de evidência na própria linha.
