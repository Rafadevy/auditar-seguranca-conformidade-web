# Continuous Security Governance V5.0

Skill de auditoria de segurança e conformidade para sites, APIs e SaaS. O agente revisa **96 controles em seis domínios** e registra as evidências em JSON. Um motor Python valida esse registro e calcula o *Production Gate*: a decisão de liberação para o escopo auditado.

**[Guia de uso](GUIA-V5.md)** · **[Checklist de auditoria](auditar-seguranca-conformidade-web/references/checklist.md)** · **[Relatório de exemplo](auditar-seguranca-conformidade-web/examples/relatorio-sintetico.json)**

## Por onde começar

**[Estudo de caso: ValidaPro](auditar-seguranca-conformidade-web/examples/validapro/README.md).** Veja a aplicação da skill a um SaaS fictício criado para testes: 65 dos 96 controles avaliados, com evidências, critérios de aceite e uma decisão hipotética de não liberar. O exemplo inclui o relatório comentado e a matriz JSON V5.

| Objetivo | Primeiro passo |
| --- | --- |
| Auditar um projeto | Instale a pasta [`auditar-seguranca-conformidade-web/`](auditar-seguranca-conformidade-web/) inteira no diretório de skills do agente. O [guia](GUIA-V5.md) traz um pedido de auditoria com alvo, revisão, ambiente e escopo. |
| Experimentar o motor localmente | Execute o exemplo abaixo. Ele usa dados fictícios e dispensa a instalação da skill em um agente. |
| Avaliar uma liberação | Valide o relatório da revisão com `--ci` e interprete o código de saída conforme a tabela de decisão abaixo. |

### Executar o exemplo

Com Python 3.10+ em um ambiente virtual ativo, execute **a partir da raiz deste repositório**:

```sh
cd auditar-seguranca-conformidade-web
python -m pip install -r requirements.txt
python -X utf8 scripts/governanca.py examples/relatorio-sintetico.json --ci
```

O exemplo deve retornar código `0`, com 96 controles atendidos, cobertura de 100% e backlog vazio. Esses números descrevem o relatório sintético. Para avaliar um projeto real, o agente precisa primeiro examinar as evidências e produzir o registro. No Windows, `-X utf8` garante a leitura correta dos status acentuados.

## O que a auditoria entrega

O checklist abrange segurança, privacidade e LGPD, transparência comercial e lojas, acessibilidade, licenças e propriedade intelectual, e operação e governança. Para cada controle, o auditor registra o status, a justificativa e a confiança. Um controle **ausente** indica falha constatada; **não verificado** indica que faltou evidência para concluir.

| Saída do motor | Como usar |
| --- | --- |
| Indicadores e backlog | Consulte a cobertura, o atendimento e os achados ordenados por severidade. Cobertura mede quanto foi avaliado; um controle avaliado pode ter falhado. |
| Comparação (`--anterior`) | Compare relatórios do mesmo alvo, ambiente e escopo. Achados que desapareceram são marcados como *não revalidados*; a correção depende de nova evidência. |
| Histórico (`--historico`) | Guarde snapshots JSON locais. O nome derivado de SHA-256 evita repetir conteúdo idêntico. |
| Dashboard (`--dashboard`) | Gere um HTML estático com o resumo executivo. O backlog detalhado permanece na saída JSON. |

## Como interpretar o Production Gate

O motor aplica a primeira condição satisfeita, de cima para baixo. Se a decisão declarada no relatório divergir do cálculo, o registro é inválido.

| Condição | Decisão | Saída com `--ci` |
| --- | --- | --- |
| Achado P0/P1 ou bloqueio explícito | Não liberar | `2` |
| Nenhum controle aplicável, controle crítico não atendido, baixa confiança em controle avaliado ou cobertura declarada insuficiente | Inconclusivo | `2` |
| Achado P2/P3 | Liberar condicionalmente, com aceite humano | `2` |
| Nenhuma das condições anteriores | Sem bloqueios identificados no escopo | `0` |

O código `1` indica falha de validação ou de operação. **Em pipelines, use `--ci`:** sem essa opção, o comando pode retornar `0` mesmo quando a decisão é *Não liberar*. O motor verifica a consistência dos registros; a autenticidade das evidências e a decisão final cabem à equipe.

## Mapa do repositório

| Recurso | Conteúdo |
| --- | --- |
| [Guia passo a passo](GUIA-V5.md) | Solicitação de auditoria, comandos de comparação, histórico, dashboard e uso em CI/CD. |
| [SKILL.md](auditar-seguranca-conformidade-web/SKILL.md) | Instruções que orientam o agente durante a revisão. |
| [Referências](auditar-seguranca-conformidade-web/references/) | Checklist, perfis, metodologia, padrões, modelo de relatório e [esquema JSON](auditar-seguranca-conformidade-web/references/registro.schema.json). |
| [Motor Python](auditar-seguranca-conformidade-web/scripts/governanca.py) | Validação, indicadores, comparação e decisão de liberação. |
| [Exemplos](auditar-seguranca-conformidade-web/examples/) | Relatório sintético e dashboard HTML para inspeção local. |
| [Testes unitários](auditar-seguranca-conformidade-web/tests/) | Oito testes do motor. Na pasta da skill, execute `python -X utf8 -m unittest discover -s tests -v`. |
| [Cenários comportamentais](auditar-seguranca-conformidade-web/evals/casos.md) | Dezesseis cenários para avaliar o agente separadamente da suíte Python. |

Licença: [Apache 2.0](LICENSE).
