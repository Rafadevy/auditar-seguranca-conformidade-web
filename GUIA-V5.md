# Auditoria de segurança e conformidade web — guia da V5.0

Use `auditar-seguranca-conformidade-web` para revisar um site, API ou SaaS antes de uma liberação ou para acompanhar pendências entre revisões. O agente examina as evidências e prepara o relatório. O motor Python recebe esse relatório em JSON, verifica sua consistência e calcula os indicadores e a decisão de liberação (*Production Gate*). Executar o Python sozinho não audita um projeto.

## 1. Solicitar uma auditoria no OpenCode

Exemplo de pedido (substitua os campos entre colchetes):

> @auditar-seguranca-conformidade-web revise [caminho do projeto], revisão [commit], para liberação em [ambiente]. O escopo autorizado é [componentes]. Entregue um resumo executivo, o registro JSON sanitizado e o backlog. Indique o que não pôde ser verificado.

A revisão é somente leitura: o agente inspeciona código, configurações, documentos e páginas acessíveis, sem executar código do alvo ou alterar seu estado. O checklist contém **96 controles em seis domínios**: segurança; privacidade e LGPD; transparência comercial e lojas; acessibilidade; licenças e propriedade intelectual; operação e governança.

Cada controle recebe um status: `Atendido`, `Parcial`, `Ausente`, `Não se aplica` ou `Não verificado`. Use **Não verificado** quando faltar evidência; **Ausente** registra uma falha constatada. O relatório deve identificar as evidências por localização, sem copiar credenciais nem dados pessoais. O backlog liga cada achado aos controles afetados e registra severidade, componente, ação, responsável sugerido e critério de aceite.

## 2. Experimentar com o relatório sintético

No PowerShell, entre na pasta instalada. Use Python 3.10+ em um ambiente confiável. Se `jsonschema` ainda não estiver disponível, instale as dependências nesse ambiente com `python -m pip install -r requirements.txt`.

```powershell
Set-Location "$HOME\.config\opencode\skills\auditar-seguranca-conformidade-web"
python -X utf8 scripts/governanca.py examples/relatorio-sintetico.json --ci
$LASTEXITCODE
```

**Resultado esperado:** 96 controles atendidos, cobertura e atendimento de 100%, backlog vazio, gate `SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO` e código `0`. Esses resultados pertencem ao exemplo fictício.

Use `-X utf8` no Windows: a V5.0 lê o arquivo de esquema usando a codificação padrão do Python. Em um ambiente com outra codificação, um status válido como `Não verificado` pode ser rejeitado.

## 3. Validar, comparar e guardar relatórios reais

Nos exemplos abaixo, `$atual` e `$anterior` são caminhos para relatórios JSON sanitizados. `$historico` é uma pasta autorizada fora do projeto auditado e `$painel` é o caminho de destino do HTML, em uma pasta existente.

| Objetivo | Comando (na pasta da skill) |
|---|---|
| Validar o relatório e imprimir o resumo JSON com backlog | `python -X utf8 scripts/governanca.py "$atual"` |
| Comparar com a auditoria anterior | `python -X utf8 scripts/governanca.py "$atual" --anterior "$anterior"` |
| Salvar um snapshot e gerar um painel estático | `python -X utf8 scripts/governanca.py "$atual" --historico "$historico" --dashboard "$painel"` |
| Aplicar a política de liberação em CI/CD | `python -X utf8 scripts/governanca.py "$atual" --ci` |

O registro deve seguir o [esquema V5](auditar-seguranca-conformidade-web/references/registro.schema.json). O auditor define os controles críticos e declara se a cobertura é suficiente e se há bloqueio explícito. O motor verifica os vínculos entre controles e achados e rejeita um gate declarado que diverge do calculado. **Cobertura** é a proporção dos controles aplicáveis avaliados como atendidos, parciais ou ausentes; **atendimento** conta apenas os atendidos sobre o mesmo total. Cobertura de 100% pode coexistir com um bloqueio.

A comparação exige alvo, ambiente e escopo iguais. A identidade de um achado é a combinação de componente, causa e conjunto de controles. A saída distingue novos, persistentes, agravados e não revalidados. Um achado que desapareceu precisa de nova evidência para ser considerado corrigido.

O histórico usa um nome derivado de SHA-256 para evitar duplicação de conteúdo; ele não autentica as evidências. O dashboard mostra o resumo sem o backlog detalhado e sobrescreve o HTML de destino se ele já existir.

## 4. Interpretar o Production Gate

O motor usa a **primeira condição aplicável**, nesta ordem:

| Condição | Gate |
|---|---|
| Achado P0/P1 ou bloqueio explícito | `NÃO LIBERAR` |
| Nenhum controle aplicável, algum crítico não atendido, baixa confiança em controle avaliado ou cobertura declarada insuficiente | `INCONCLUSIVO` |
| Achado P2/P3 | `LIBERAR CONDICIONALMENTE` |
| Nenhuma das condições anteriores | `SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO` |

**Códigos de saída:** com `--ci`, `0` indica relatório válido sem bloqueios no escopo; `2` indica relatório válido com qualquer outro gate, inclusive liberação condicional. `1` indica erro de validação ou de operação. **Sem `--ci`, `0` indica execução bem-sucedida mesmo quando o gate é `NÃO LIBERAR`.** A integração é por linha de comando; cabe ao pipeline associar o relatório à revisão que será liberada. A decisão final é humana.

## 5. Testes e referências

Execute `python -X utf8 -m unittest discover -s tests -v` na pasta da skill. Os oito testes unitários passaram nesse modo na instalação Windows. Eles verificam o motor Python; os [16 cenários de comportamento do agente](auditar-seguranca-conformidade-web/evals/casos.md) são uma avaliação separada e não foram executados nesta validação.

| Para consultar | Arquivo |
|---|---|
| Instruções de execução da auditoria | [SKILL.md](auditar-seguranca-conformidade-web/SKILL.md) |
| Controles, aplicabilidade e classificação | [Checklist](auditar-seguranca-conformidade-web/references/checklist.md), [perfis](auditar-seguranca-conformidade-web/references/perfis.md) e [metodologia](auditar-seguranca-conformidade-web/references/metodologia.md) |
| Mapeamentos normativos e estrutura de entrega | [Padrões](auditar-seguranca-conformidade-web/references/padroes.md) e [relatório](auditar-seguranca-conformidade-web/references/relatorio.md) |
| Contrato do motor e limites de automação | [Governança](auditar-seguranca-conformidade-web/references/governanca.md) |
| Exemplo completo de entrada e visualização | [JSON sintético](auditar-seguranca-conformidade-web/examples/relatorio-sintetico.json) e [dashboard HTML](auditar-seguranca-conformidade-web/examples/dashboard.html) |
