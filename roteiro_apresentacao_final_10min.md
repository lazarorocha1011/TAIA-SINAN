# Roteiro de Apresentação Final (Máx. 10 Minutos) — Modelagem Baseada em Árvores (SINAN TB)

**Arquivo de Slides**: `apresentacao_final_modelos_tb.pptx` (11 slides widescreen 16:9)  
**Duração Planejada**: ~09m45s (margem de segurança para o teto de 10 minutos)  
**Divisão Equilibrada**:
- **Kevin Luís Alves de Lima**: Slides 1 a 6 (00:00 – 04:55 | Protocolo, Atividade 5, grades dos 3 modelos e justificativa dos hiperparâmetros)
- **Lázaro Felipe da Rocha Santos**: Slides 7 a 11 (04:55 – 09:45 | Validação cruzada, 4 matrizes de confusão, métricas no teste e escolha do Random Forest)

---

## Slide 01 — Capa e Contextualização do Entregável Final
- **Apresentador**: Kevin Lima
- **Tempo**: `00:00 – 00:40 (40s)`
- **Fala sugerida**:
  > Bom dia a todos! Eu sou o Kevin Lima e, junto com o Lázaro Santos, vou apresentar os resultados finais da nossa modelagem preditiva para triagem de risco de óbito por tuberculose pulmonar no SINAN (2014 a 2024). Partindo dos 599.318 pacientes e 22 atributos selecionados no pré-processamento, cobriremos a Atividade 5 de Grid Search com Árvore de Decisão e a Atividade Final comparando Decision Tree, Random Forest e XGBoost focados em sensibilidade.

## Slide 02 — Protocolo Experimental e Balanceamento Intra-Dobra
- **Apresentador**: Kevin Lima
- **Tempo**: `00:40 – 01:35 (55s)`
- **Fala sugerida**:
  > Seguindo a orientação das atividades, descartamos o treino pré-balanceado da Atividade 4 e voltamos ao treino original com 479.454 registros e 5,10% de óbitos, mantendo o teste de 119.864 casos 100% isolado. Construímos um Pipeline do imbalanced-learn com validação cruzada estratificada de 5 dobras e random_state=42 em tudo. Dentro de cada rodada, a mediana de contatos examinados, o One-Hot Encoding e o Random Undersampling 1:1 são aplicados somente nas 4 dobras de treinamento, enquanto a dobra de validação e o conjunto de teste permanecem na proporção real de 5,10% de óbitos.

## Slide 03 — Atividade 5: Critério de Busca e Top 5 Combinações
- **Apresentador**: Kevin Lima
- **Tempo**: `01:35 – 02:25 (50s)`
- **Fala sugerida**:
  > Na Atividade 5 não usamos a acurácia comum porque, com 94,9% de curas, prever cura para todos daria quase 95% de acerto sem detectar nenhum óbito. Usamos a acurácia balanceada e testamos 24 combinações variando max_depth em 6 níveis e min_samples_leaf em 4 níveis. Na tabela vemos as 5 melhores combinações comparadas à árvore padrão, que ficou em último lugar (24º) com 68,18% por sobreajuste. A melhor árvore foi max_depth=12 com min_samples_leaf=50, atingindo 74,44% de acurácia balanceada.

## Slide 04 — Atividade 5: Comparação na Validação e no Teste + Matriz de Confusão
- **Apresentador**: Kevin Lima
- **Tempo**: `02:25 – 03:20 (55s)`
- **Fala sugerida**:
  > Aqui apresentamos a tabela completa comparando a árvore padrão com a melhor árvore na validação e no teste, ao lado da matriz de confusão da melhor árvore no teste. Reparem como os números da validação se confirmam no teste sem sobreajuste: a acurácia balanceada subiu de 68,28% na árvore padrão para 74,74% na melhor árvore. Na prática, no conjunto de teste, limitar a profundidade em 12 e exigir 50 casos por folha permitiu identificar 4.468 óbitos — 359 óbitos a mais que a árvore padrão — além de eliminar exatos 8.000 falsos alarmes.

## Slide 05 — Atividade Final: Espaço de Busca dos Três Modelos
- **Apresentador**: Kevin Lima
- **Tempo**: `03:20 – 04:05 (45s)`
- **Fala sugerida**:
  > Na Atividade Final, ampliamos o experimento para três arquiteturas baseadas em árvores: Decision Tree com 24 combinações, Random Forest com 27 combinações e XGBoost com uma grade enxuta de 27 combinações, totalizando 390 treinamentos nas 5 dobras. Como trabalhamos com triagem em saúde pública, mudamos o critério do GridSearchCV para refit='sensibilidade', mantendo exatamente o mesmo treino, teste, balanceamento intra-dobra e semente 42.

## Slide 06 — Justificativa dos Hiperparâmetros e dos Valores Escolhidos
- **Apresentador**: Kevin Lima
- **Tempo**: `04:05 – 04:55 (50s)`
- **Fala sugerida**:
  > Mas por que escolhemos exatamente esses hiperparâmetros e esses valores? Cada um controla um aspecto central do equilíbrio entre subajuste e sobreajuste nas cerca de 39 mil linhas balanceadas de cada dobra. O max_depth limita a complexidade das regras: na Decision Tree varremos de 4 até None para incluir o padrão na grade; no Random Forest testamos 3 regimes (6, 12 e None), pois o bagging tolera árvores mais fundas; já no XGBoost usamos árvores rasas (3, 5 e 7), porque o boosting soma correções sequenciais. O min_samples_leaf testou o padrão 1 contra folhas de 50, 200 e 500 casos para impedir decisões baseadas em ruídos — e 50 foi justamente o grande responsável pelo ganho de generalização. Por fim, n_estimators em 100, 200 e 300 e learning_rate em 0,01, 0,05 e 0,10 cobrem desde aprendizado conservador até mais ágil mantendo grades enxutas de 27 combinações para tempo de execução viável. Passo agora a palavra ao Lázaro.

## Slide 07 — Resultados na Validação Cruzada e Definição do Vencedor
- **Apresentador**: Lázaro Santos
- **Tempo**: `04:55 – 05:50 (55s)`
- **Fala sugerida**:
  > Obrigado, Kevin! Seguindo o protocolo sem vazamento, a escolha do modelo vencedor foi definida aqui na validação cruzada, antes de tocar no teste. O Random Forest com 100 árvores, sem limite de profundidade e mínimo de 50 casos por folha venceu com 77,49% de sensibilidade média e baixo desvio de 0,56%, mantendo 73,35% de especificidade. O XGBoost ficou muito próximo com 76,94% de sensibilidade e AUC de 0,8511, enquanto a Decision Tree única ficou em 75,80%, mas com o dobro de variância entre as dobras (1,26%).

## Slide 08 — Matrizes de Confusão dos Quatro Modelos no Conjunto de Teste
- **Apresentador**: Lázaro Santos
- **Tempo**: `05:50 – 06:55 (1m05s)`
- **Fala sugerida**:
  > Neste slide vemos as quatro matrizes de confusão avaliadas uma única vez nos 119.864 pacientes do teste: a árvore da Atividade 5, a Decision Tree por sensibilidade, o Random Forest e o XGBoost. A primeira linha de cada matriz soma as 113.755 curas reais, divididas em Verdadeiros Negativos à esquerda e Falsos Positivos à direita. A segunda linha soma os 6.109 óbitos reais, divididos em Falsos Negativos à esquerda e Verdadeiros Positivos à direita. O Random Forest capturou o maior número absoluto de óbitos: 4.732 Verdadeiros Positivos e apenas 1.377 Falsos Negativos — 264 óbitos detectados a mais que a árvore da Atividade 5 e 36 a mais que o XGBoost.

## Slide 09 — Tabela Completa das Seis Métricas no Conjunto de Teste
- **Apresentador**: Lázaro Santos
- **Tempo**: `06:55 – 07:55 (1m00s)`
- **Fala sugerida**:
  > Consolidando todas as métricas exigidas no teste: o Random Forest confirmou o primeiro lugar em Sensibilidade com 77,46%, praticamente cravando os 77,49% da validação cruzada, com AUC de 0,8378 e Especificidade de 73,99%. Um achado interessante é que a Decision Tree única escolhida por sensibilidade caiu de 75,80% na validação para 72,29% no teste, ficando abaixo até da árvore da Atividade 5 (73,14%), o que comprova como árvores isoladas sofrem maior variância que os comitês. Já o XGBoost alcançou 76,87% de sensibilidade e liderou Especificidade (77,34%), Precisão (15,41%), F1 (0,2567), Acurácia (77,31%) e AUC (0,8519).

## Slide 10 — Decisão Prática: Por que Escolhemos o Random Forest
- **Apresentador**: Lázaro Santos
- **Tempo**: `07:55 – 09:05 (1m10s)`
- **Fala sugerida**:
  > Qual modelo escolheríamos para usar na prática no SUS e por quê? Escolhemos o Random Forest. Primeiro, porque ele venceu o critério definido antes do teste — maior sensibilidade na validação cruzada — e confirmou essa liderança no teste com 77,46%, detectando 4.732 óbitos. Segundo, pela assimetria de custos na atenção básica: um Falso Negativo significa perder a chance de intervir num paciente que vai morrer de tuberculose, enquanto um Falso Positivo significa apenas incluir um paciente que vai se curar no Tratamento Diretamente Observado e em consultas mais frequentes, uma ação protetiva e sem dano. Reconhecemos que, em municípios com equipes muito sobrecarregadas, o XGBoost seria uma excelente alternativa por gerar 3.804 alertas a menos com AUC de 0,8519; mas, priorizando a maior sensibilidade e proteção à vida, nossa escolha prática é o Random Forest.

## Slide 11 — Síntese da Jornada e Encerramento
- **Apresentador**: Lázaro Santos & Kevin Lima
- **Tempo**: `09:05 – 09:45 (40s)`
- **Fala sugerida**:
  > Para concluir dentro dos nossos 10 minutos: saímos de uma base bruta de 884 mil registros e 108 colunas, eliminamos todos os vazamentos temporais e casos pós-óbito, selecionamos 22 variáveis clínicas e sociais no diagnóstico, corrigimos o protocolo de balanceamento para atuar estritamente dentro de cada dobra da validação cruzada e chegamos ao Random Forest capaz de identificar 77,46% dos óbitos por tuberculose pulmonar logo na entrada do paciente no SUS. Muito obrigado pela atenção e ficamos à disposição para dúvidas!
