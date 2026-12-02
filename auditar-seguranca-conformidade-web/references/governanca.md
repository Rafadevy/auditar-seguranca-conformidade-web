# Governança contínua
Use Python 3.10+ e jsonschema 4.x em ambiente confiável separado do alvo. O script recebe exclusivamente JSON sanitizado; não acessa rede, não inspeciona o projeto e não executa conteúdo do relatório. A instalação da dependência é manual e autorizada.

## Comandos
```sh
python scripts/governanca.py relatorio.json
python scripts/governanca.py relatorio.json --anterior anterior.json --historico historico --dashboard dashboard.html
python scripts/governanca.py relatorio.json --ci
python -m unittest discover -s tests -v
```
O modo CI retorna 0 apenas para relatório válido sem bloqueios, 2 para demais gates e 1 para erro. Sem --ci, 0 significa consistência, não aprovação. O histórico usa hash do conteúdo para evitar duplicação, não é armazenamento imutável nem assinado. Proteja o diretório e não publique relatórios reais como artefatos públicos. O dashboard HTML é estático e escapa conteúdo. Use destinos exclusivos; dashboard pode sobrescrever o arquivo indicado.

## Contrato V5
Além dos campos V4, informe escopo estável, revisão, controles críticos definidos antes da avaliação, cobertura_suficiente, bloqueio_explicito e achados estruturados. Para controles críticos inaplicáveis, retire da lista somente com justificativa no relatório. Cada achado contém componente, causa estável, controles, severidade, evidência sanitizada, ação, aceite e responsável sugerido. Mantenha vínculos bidirecionais. O script valida estrutura, vínculos, métricas e precedência do gate; não verifica autenticidade de evidência, completude da lista crítica, severidade ou validade jurídica. Relatórios V4 precisam ser enriquecidos manualmente, sem inventar dados.

## Comparação
Compare apenas alvo, ambiente e escopo iguais. A identidade usa componente, causa e conjunto de controles; mudanças nesses campos podem parecer novos achados. Agravamento é detectado em identidades iguais. Ausência de achado anterior significa não revalidado, nunca corrigido automaticamente. Para declarar correção, registre nova evidência direta em relatório humano. Regressão de achado já corrigido exige revisão do histórico completo; comparação automática cobre somente dois snapshots.

## CI/CD
Em pipeline confiável, obtenha relatório produzido por auditor autorizado, instale dependência revisada em ambiente isolado e execute o modo --ci. Não execute código de pull requests não confiáveis com segredos. O exemplo abaixo é um passo de shell, não um pipeline instalado:
```sh
python scripts/governanca.py relatorio.json --ci
```
O gate não substitui aprovação humana nem garante que o relatório corresponda ao commit; o pipeline deve verificar essa associação externamente.
