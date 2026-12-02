# Modelo de relatório
1. Identificação: alvo, data, versão/commit, ambiente, autorização, perfis e fontes.
2. Resumo executivo: gate e justificativa, contagens por status, cobertura e atendimento, achados P0–P4, lacunas críticas.
3. Matriz integral: ID | controle | componente/ambiente | status | evidência/local | confiança | achados associados. Inclua todos os IDs, inclusive NA e não verificados.
4. Achados: ID estável (A-001 etc.), controles associados, componente, fato observado, fonte sanitizada, impacto, probabilidade, severidade, confiança, risco residual, correção, responsável sugerido, critério de aceite. Não reproduza payloads, segredos ou dados pessoais.
5. Backlog: ações imediatas, pré-produção e próximo ciclo; dependências, prazo sugerido, aceite verificável. Não invente responsáveis nominais.
6. Lacunas: controle, motivo, evidência necessária, prioridade de validação e responsável sugerido.
7. Reauditoria (se aplicável): novos, persistentes, corrigidos e não revalidados.
8. Limitações: amostragem, ferramentas, ambientes, fontes externas e revisão jurídica; nenhuma garantia de segurança.

Antes de entregar: IDs únicos e completos; totais reconciliados; gate consistente; fontes reais; valores sensíveis removidos; nenhuma ação de teste executada; recomendações distinguíveis de fatos.

## Referências externas
Inclua fonte, edição, identificador, URL, data e confirmação (indicativa, confirmada ou não verificada) para cada achado pertinente. Separe resultado do controle interno de avaliação de requisito externo. Não declare certificação.
