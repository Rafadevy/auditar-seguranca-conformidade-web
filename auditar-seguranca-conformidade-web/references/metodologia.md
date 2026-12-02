# Metodologia e gate

## Status e confiança
- Atendido: evidência suficiente para todo o controle aplicável no escopo; explicite ambiente. Parcial: implementação observada incompleta ou contraditória. Ausente: evidência positiva de falha ou ausência após busca delimitada suficiente. Não se aplica: justificativa verificável de inaplicabilidade. Não verificado: evidência insuficiente, inclusive declaração isolada.
- Evidência: observada, declarada ou pendente; registre fonte, localização sanitizada, ambiente, data/revisão e descrição. Confiança alta = evidência direta e abrangente; média = direta mas limitada; baixa = indireta ou incompleta. Não confunda confiança com severidade. Um controle composto só é Atendido se todas as partes aplicáveis tiverem evidência suficiente.
- Se código e política divergem, registre a contradição, não escolha arbitrariamente uma fonte. Não verificado não recebe severidade de vulnerabilidade confirmada; pode receber prioridade de validação.

## Risco
Impacto: 1 limitado, 2 moderado, 3 significativo, 4 grave (dados sensíveis, fraude relevante, indisponibilidade crítica, dano a direitos). Probabilidade contextual: 1 remota, 2 condicionada, 3 plausível, 4 alta exposição. Multiplique impacto por probabilidade: 1–3 P3; 4–7 P2; 8–16 P1. P0 somente quando evidência suficiente mostra dano grave imediato ou exposição crítica concreta. P4 é observação sem falha demonstrada. Se fatores forem desconhecidos, registre intervalo ou severidade provisória e explique; não invente probabilidade. Ajustes exigem justificativa. Acessibilidade e privacidade não são automaticamente de baixa severidade.

## Gate (ordem de precedência)
1. NÃO LIBERAR: P0/P1 não resolvido, ou bloqueio explícito aplicável de segurança, direitos ou negócio identificado.
2. INCONCLUSIVO: não há bloqueio confirmado, mas controle crítico aplicável não verificado, evidência de baixa confiança sobre risco relevante, ou cobertura insuficiente. Identifique controles críticos conforme perfil antes da avaliação; não os remova para melhorar métricas.
3. LIBERAR CONDICIONALMENTE: sem condições anteriores, mas pendências P2/P3 exigem aceite de risco humano, responsável e prazo.
4. SEM BLOQUEIOS IDENTIFICADOS NO ESCOPO: controles críticos aplicáveis atendidos e evidência suficiente, sem pendências impeditivas; não equivale a autorização de produção.

## Cobertura
N = total de IDs; NA = Não se aplica; A = Atendido; P = Parcial; U = Ausente; V = Não verificado. N = NA+A+P+U+V. Aplicáveis = N−NA. Cobertura de avaliação = (A+P+U)/(N−NA). Atendimento evidenciado = A/(N−NA). Se denominador zero, informe não calculável. Exiba contagens e percentuais separados; não chame cobertura de segurança. Separe número de achados de número de controles.

## Reauditoria
Compare versão, ambiente e escopo. Corrigido exige nova evidência direta; não revalidado mantém histórico e não conta como corrigido. Registre risco residual e aceite humano, sem alterar status factual por aceite.

### Regra operacional V5
O validador adota interpretação conservadora: qualquer controle da lista crítica com status diferente de Atendido, qualquer confiança baixa em controle avaliado ou cobertura insuficiente resulta em INCONCLUSIVO, salvo bloqueio de precedência superior. A lista crítica contém somente controles aplicáveis e deve ser definida antes da avaliação. A cobertura suficiente e os bloqueios explícitos são entradas justificadas pelo auditor. O script não determina severidade a partir da evidência.
