# Checklist de segurança e conformidade web

## Como usar

Avalie cada item com um dos status definidos no `SKILL.md`:

-   **Atendido:** evidência direta suficiente.
-   **Parcial:** implementação incompleta ou inconsistente.
-   **Ausente:** evidência demonstra que o controle não existe ou está
    incorreto.
-   **Não se aplica:** justificar.
-   **Não verificado:** evidência ou acesso insuficiente.

Registre localização, tipo de evidência (observada/declarada/pendente),
risco, recomendação e validação. A existência de uma biblioteca ou
configuração, isoladamente, não comprova que o controle funciona.


------------------------------------------------------------------------

## 1. Segurança

### Identidade, autenticação e sessão

-   [ ] **1.1** Painéis, contas e serviços não utilizam credenciais
    padrão; credenciais fracas ou compartilhadas são tratadas
    adequadamente.
-   [ ] **1.2** Autenticação administrativa tem proteção proporcional ao
    risco, incluindo MFA quando aplicável.
-   [ ] **1.3** Login, recuperação de senha e fluxos de autenticação
    limitam tentativas e dificultam automação abusiva.
-   [ ] **1.4** Recuperação e redefinição de senha usam tokens
    temporários, imprevisíveis, de uso limitado e sem revelar se uma
    conta existe.
-   [ ] **1.5** Sessões são protegidas: expiração adequada, invalidação
    no logout e após eventos relevantes, rotação de identificador e
    proteção contra fixação/roubo de sessão.
-   [ ] **1.6** Cookies de sessão usam atributos adequados (`Secure`,
    `HttpOnly`, `SameSite`) conforme o fluxo.

### Autorização e proteção de dados

-   [ ] **1.7** A autorização é aplicada no servidor em cada recurso e
    operação sensível; não depende apenas da interface.
-   [ ] **1.8** Há proteção contra acesso horizontal/vertical indevido,
    incluindo IDOR/BOLA e escalonamento de privilégios.
-   [ ] **1.9** Segredos, chaves e credenciais ficam fora do código e do
    histórico Git; segredos expostos foram revogados/rotacionados.
-   [ ] **1.10** Dados sensíveis são minimizados e protegidos em
    trânsito e em repouso, conforme risco e arquitetura.
-   [ ] **1.11** Banco de dados, caches, painéis administrativos e
    serviços internos não ficam expostos publicamente sem necessidade e
    controles adequados.
-   [ ] **1.12** Backups e dumps não são servidos por diretórios
    públicos nem baixáveis sem autorização.
-   [ ] **1.13** Ambientes de desenvolvimento, homologação, preview e
    teste não expõem dados ou funções sensíveis publicamente.

### Aplicação, APIs e infraestrutura

-   [ ] **1.14** Produção não expõe stack traces, mensagens detalhadas,
    debug ou páginas de diagnóstico sensíveis.
-   [ ] **1.15** HTTPS é aplicado em todo o site; TLS e certificados são
    configurados adequadamente.
-   [ ] **1.16** Proteções contra SQL/NoSQL injection, XSS e CSRF são
    apropriadas à arquitetura e aos fluxos.
-   [ ] **1.17** CORS permite somente origens necessárias; não é tratado
    como mecanismo de autenticação ou autorização.
-   [ ] **1.18** APIs, formulários e operações custosas possuem rate
    limit, quotas e controles contra abuso; serviços pagos (incluindo
    IA) têm limites de custo quando aplicável.
-   [ ] **1.19** Uploads validam tipo, tamanho e conteúdo, armazenam
    arquivos de forma segura e impedem execução/acesso indevido.
-   [ ] **1.20** Webhooks validam autenticidade, integridade, replay e
    origem conforme o provedor.
-   [ ] **1.21** Headers de segurança são avaliados, incluindo CSP,
    HSTS, `X-Content-Type-Options` e políticas de framing/referrer
    quando aplicáveis.
-   [ ] **1.22** Proteção contra SSRF e acesso a serviços/metadados
    internos é considerada em funcionalidades que buscam URLs ou acessam
    destinos fornecidos pelo usuário.
-   [ ] **1.23** Erros e logs não expõem tokens, segredos, dados
    pessoais ou conteúdo sensível.
-   [ ] **1.24** Dependências diretas e transitivas são inventariadas e
    verificadas contra vulnerabilidades conhecidas; versões e contexto
    de uso são considerados.
-   [ ] **1.25** Configuração de permissões, contas de serviço, firewall
    e rede segue privilégio mínimo (validar infraestrutura quando não
    visível no código).
-   [ ] **1.26** Funcionalidades de negócio críticas possuem controles
    contra abuso, fraude, automação e manipulação de fluxo.

- [ ] **1.27** Isolamento entre tenants e escopo de consultas, caches, arquivos e tarefas assíncronas.
- [ ] **1.28** Validação de esquemas de entrada e campos autorizados em atualizações; evitar atribuição massiva.
- [ ] **1.29** Tokens e integrações OAuth/OIDC verificam emissor, destinatário, validade e fluxo aplicável.
- [ ] **1.30** Redirecionamentos, caminhos de arquivos e desserialização são restritos conforme arquitetura.
- [ ] **1.31** Dados sensíveis não são incorporados a bundles, caches públicos ou respostas excessivas.
- [ ] **1.32** Em funções de IA, conteúdo não confiável não concede privilégios a ferramentas; dados, ações e custos têm limites e aprovação proporcional.

## 2. Privacidade e LGPD

-   [ ] **2.1** Existe aviso/política de privacidade acessível, claro e
    coerente com os tratamentos efetivos.
-   [ ] **2.2** Finalidades, categorias de dados, compartilhamentos,
    retenção e papéis dos agentes de tratamento estão documentados.
-   [ ] **2.3** Cada finalidade possui base legal adequada e
    documentada; consentimento é solicitado quando essa for a base
    aplicável, sem presumir que todo tratamento depende dele.
-   [ ] **2.4** A coleta é limitada ao necessário para as finalidades
    informadas.
-   [ ] **2.5** Direitos dos titulares possuem canal e processo para
    atendimento, incluindo confirmação, acesso, correção e demais
    direitos aplicáveis.
-   [ ] **2.6** Há processo para exclusão, anonimização ou bloqueio
    quando cabível, considerando obrigações de retenção e cópias de
    segurança.
-   [ ] **2.7** Prazos e critérios de retenção estão definidos e são
    aplicados nos sistemas e integrações.
-   [ ] **2.8** Operadores e fornecedores relevantes são identificados;
    contratos e instruções de tratamento são avaliados.
-   [ ] **2.9** SDKs, pixels, analytics e terceiros são inventariados e
    avaliados quanto a dados coletados e compartilhados.
-   [ ] **2.10** Cookies e tecnologias semelhantes são explicados;
    preferências são respeitadas quando aplicável. Banner não substitui
    base legal.
-   [ ] **2.11** Tratamentos envolvendo crianças e adolescentes
    consideram as regras específicas e o melhor interesse, quando
    aplicável.
-   [ ] **2.12** Comunicações de marketing possuem base legal,
    transparência e mecanismo de descadastro quando aplicável.
-   [ ] **2.13** Se houver aplicativo com criação de conta distribuído
    em loja que exija exclusão dentro do app, o fluxo atende às regras
    aplicáveis da loja.
-   [ ] **2.14** Há processo para avaliar e responder a incidentes
    envolvendo dados pessoais e cumprir obrigações de comunicação
    aplicáveis.
-   [ ] **2.15** Transferências internacionais e uso de provedores
    externos são identificados e avaliados quando aplicável.
-   [ ] **2.16** A política pública corresponde ao comportamento real do
    produto; divergências são registradas.

> A avaliação documental não equivale a parecer jurídico nem comprova,
> sozinha, conformidade com a LGPD. A base legal e as obrigações
> dependem do contexto do tratamento.

- [ ] **2.17** Inventário de tratamentos, fluxos e responsáveis permite rastrear finalidades e compartilhamentos.
- [ ] **2.18** Processos de avaliação de risco de privacidade e documentação de impacto quando cabíveis.

## 3. Transparência comercial e lojas

-   [ ] **3.1** Termos de uso estão disponíveis e descrevem
    adequadamente o serviço.
-   [ ] **3.2** Preços, planos, limites e condições são apresentados de
    forma clara antes da contratação.
-   [ ] **3.3** Cobranças recorrentes, períodos de teste, renovação e
    condições de pagamento são transparentes.
-   [ ] **3.4** Cancelamento é acessível e não cria obstáculos
    indevidos; regras específicas de loja/plataforma são observadas.
-   [ ] **3.5** Política de reembolso informa condições e canais,
    respeitando a legislação aplicável.
-   [ ] **3.6** Identificação do fornecedor, dados cadastrais e canais
    de contato exigidos para o negócio estão disponíveis.
-   [ ] **3.7** Publicidade, patrocínios e conteúdo promocional são
    identificados de forma clara.
-   [ ] **3.8** Depoimentos, avaliações e métricas são autênticos,
    verificáveis e apresentados sem distorção.
-   [ ] **3.9** Direitos de uso, licenças e limitações do
    conteúdo/serviço são explicados.
-   [ ] **3.10** Uso de IA é informado quando material para a decisão do
    usuário ou quando exigido por lei/plataforma; limitações relevantes
    não são ocultadas.
-   [ ] **3.11** Não há padrões de interface enganosos que induzam
    contratação, consentimento ou compartilhamento.
-   [ ] **3.12** Não há taxas, condições ou limitações relevantes
    ocultadas.
-   [ ] **3.13** Não há avaliações falsas, compradas ou manipuladas.
-   [ ] **3.14** Promessas comerciais são compatíveis com as capacidades
    reais do produto.
-   [ ] **3.15** Regras específicas das lojas e plataformas de
    distribuição foram verificadas na versão vigente, quando aplicável.

- [ ] **3.16** Operações financeiras verificam valores e estados no servidor, evitando cobrança duplicada e inconsistências.

## 4. Acessibilidade

-   [ ] **4.1** Imagens informativas possuem texto alternativo adequado;
    imagens decorativas são tratadas como decorativas.
-   [ ] **4.2** Contraste de texto, componentes e estados atende ao
    padrão adotado (preferencialmente WCAG 2.2 nível AA, quando
    aplicável).
-   [ ] **4.3** Funcionalidades essenciais podem ser operadas por
    teclado, com foco visível e ordem lógica.
-   [ ] **4.4** Campos de formulário possuem rótulos, instruções e
    mensagens de erro compreensíveis.
-   [ ] **4.5** Estrutura de títulos, landmarks e nomes acessíveis é
    coerente para tecnologias assistivas.
-   [ ] **4.6** Conteúdo não depende exclusivamente de cor, som,
    movimento ou gesto complexo.
-   [ ] **4.7** Zoom, redimensionamento e layouts responsivos não
    ocultam conteúdo ou funções essenciais.
-   [ ] **4.8** Animações e conteúdo em movimento respeitam preferências
    de redução de movimento e permitem controle quando necessário.

- [ ] **4.9** Diálogos, menus e mensagens dinâmicas possuem comportamento de foco e semântica adequados.
- [ ] **4.10** Conteúdo multimídia possui alternativas acessíveis quando aplicável.

## 5. Licenças e propriedade intelectual

-   [ ] **5.1** Fontes, imagens, ícones, vídeos, bibliotecas e outros
    ativos possuem licença compatível com o uso.
-   [ ] **5.2** Obrigações de atribuição, avisos de copyright e
    distribuição de licenças são cumpridos.
-   [ ] **5.3** Componentes open source e suas licenças são
    inventariados; incompatibilidades relevantes são encaminhadas para
    revisão.

- [ ] **5.4** Proveniência e direitos de uso de conteúdo gerado ou fornecido por terceiros são avaliados quando relevantes.

## 6. Operação e governança

-   [ ] **6.1** Backups são automatizados, protegidos e possuem
    evidência de restauração testada periodicamente.
-   [ ] **6.2** Logs têm acesso restrito, retenção definida e não
    armazenam segredos ou dados excessivos.
-   [ ] **6.3** Monitoramento e alertas cobrem eventos relevantes de
    segurança, disponibilidade e abuso.
-   [ ] **6.4** Existe plano de resposta a incidentes, com responsáveis,
    canais e etapas.
-   [ ] **6.5** Critérios e responsabilidades para notificação de
    incidentes estão definidos.
-   [ ] **6.6** Existe histórico de testes de segurança autorizados, com
    escopo, data, achados e remediações. A skill não executa esses
    testes.
-   [ ] **6.7** Alterações relevantes passam por revisão de código e
    processo de aprovação.
-   [ ] **6.8** Privilégios administrativos e contas de serviço seguem
    menor privilégio e são revisados periodicamente.
-   [ ] **6.9** Vulnerabilidades têm processo de triagem, priorização,
    correção e acompanhamento.
-   [ ] **6.10** Existe inventário de ativos, responsáveis e
    dependências críticas.
-   [ ] **6.11** Ambientes e pipelines de CI/CD protegem segredos e
    restringem permissões.
-   [ ] **6.12** Existe plano de continuidade/recuperação para serviços
    críticos, com responsáveis e objetivos documentados.
-   [ ] **6.13** Fornecedores críticos e dependências externas possuem
    avaliação e plano de contingência proporcional ao risco.


- [ ] **6.14** Auditorias de conformidade periódicas têm escopo, responsáveis, resultados e acompanhamento.
- [ ] **6.15** Artefatos de deploy e dependências possuem proveniência e controles de integridade proporcionais ao risco.
- [ ] **6.16** Há processo de rollback e revisão de mudanças críticas, com evidência de validação quando disponível.

------------------------------------------------------------------------

## Notas de interpretação

-   **CORS não substitui autenticação nem autorização.** Uma política
    CORS restritiva não impede clientes não-browser de chamar uma API.
-   **Consentimento não é a única base legal da LGPD.** A base aplicável
    deve ser analisada por finalidade e contexto.
-   **Exclusão de conta em aplicativo** depende das regras da loja e das
    características do aplicativo; validar a política vigente.
-   **Backup configurado não significa backup restaurável.** Solicitar
    evidência de teste de restauração.
-   **Dependência instalada não significa vulnerabilidade explorável.**
    Registrar versão, advisory/fonte, caminho afetado e contexto antes
    de classificar.
-   **Leitura de código não comprova configuração de nuvem ou
    comportamento em produção.** Marcar esses controles como pendentes
    quando não houver evidência externa.
-   **Este checklist é uma base de pré-auditoria**, não uma
    certificação, pentest, parecer jurídico ou garantia de ausência de
    vulnerabilidades.
