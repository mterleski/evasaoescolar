1. Introdução
1.1 Contexto do Problema
A evasão escolar no Ensino Médio é um dos problemas mais persistentes da educação pública brasileira. Embora o abandono seja influenciado por diversos fatores, as condições físicas e os recursos pedagógicos das escolas (infraestrutura) desempenham um papel relevante na capacidade das instituições de reter seus alunos.

1.2 Relevância
A permanência do aluno na escola é fundamental para o desenvolvimento socioeconômico do país. Escolas com infraestrutura precária não apenas desmotivam o estudante, mas ampliam as desigualdades educacionais. Identificar quais carências físicas estão mais ligadas à evasão permite que o poder público priorize investimentos de forma estratégica e eficiente.

1.3 Objetivo do Projeto
O objetivo deste projeto é desenvolver um modelo preditivo, utilizando o algoritmo XGBoost, capaz de classificar escolas em risco de evasão com base em 42 indicadores de infraestrutura e contexto socioeconômico. O foco técnico é maximizar o recall (0.80), garantindo que o maior número possível de escolas críticas seja identificado para intervenções preventivas.

2. Coleta de dados
2.1 Fonte dos Dados
Os dados foram extraídos de bases de dados públicas e oficiais do governo brasileiro, referentes ao ano de 2023 e 2024:
- Censo Escolar (INEP): Microdados contendo informações detalhadas sobre a infraestrutura das escolas, equipamentos e recursos humanos.
- Indicador de Nível Socioeconômico (INSE): Dados que contextualizam a realidade social das famílias dos alunos matriculados.
- Taxa de distorção de idade-série (TDI): Dados que apresentam a relação entre a série em que o aluno está matriculado e a idade prevista para aquela série.

2.2 Tipo e Volume de Dados
A base de dados final, após o cruzamento das fontes e filtragem para a rede pública, ensino médio e exclusão de escolas com dados ausentes, apresenta as seguintes características:
Quantidade de Registros: 19.764 registros.
Quantidade de Variáveis: 47 variáveis selecionadas.
Natureza dos Dados: * Numéricos: Índices como a Taxa de Abandono (alvo) e médias do INSE.
Categóricos/Binários: A grande maioria das variáveis de infraestrutura, representadas por presença ou ausência de recursos (Ex: 0 para "Não possui laboratório" e 1 para "Possui").

2.3 Limitações Conhecidas
É importante destacar os desafios encontrados durante a coleta:
Dados Faltantes (Missing Values): Algumas escolas não possuem o preenchimento completo de todos os campos de infraestrutura no Censo.
Subnotificação: A taxa de abandono depende do reporte correto das secretarias de educação, o que pode conter variações de precisão entre diferentes regiões.
Recência: Existe um gap temporal entre a coleta do Censo e a disponibilização dos microdados para análise.

2.4 Fontes de Dados
Os dados utilizados foram obtidos através dos portais de dados abertos do Governo Federal:
Microdados do Censo Escolar, Indicador de Nível Socioeconômico (INSE) e Taxas de distorção idade-série: Disponíveis no Portal do INEP. <https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais>

3. Tratamento e preparação dos dados
Nesta etapa, os dados brutos foram transformados em um conjunto estruturado, otimizando o aprendizado do algoritmo XGBoost. O foco foi reduzir a complexidade e garantir que a ausência de informações não enviesasse o modelo.

3.1 Limpeza e Filtragem
Dada a dimensão original dos microdados (mais de 450 colunas), a primeira decisão estratégica foi o recorte temático. Foram mantidas apenas as variáveis relacionadas à infraestrutura escolar e ao contexto socioeconômico (INSE), eliminando dados administrativos irrelevantes para este estudo. Além disso, a base foi filtrada para conter apenas escolas públicas com Ensino Médio, garantindo uma análise mais homogênea.

3.2 Tratamento de Valores Ausentes (NaN)
Decisão: Para as variáveis de infraestrutura (ex: presença de laboratório, biblioteca, internet), os valores nulos foram preenchidos com 0.
Justificativa: No contexto do Censo Escolar, a ausência de resposta em campos de equipamentos frequentemente indica a inexistência do recurso na unidade. Transformar NaN em 0 (ausência) evita a perda de registros importantes (linhas) que ainda continham outros dados válidos.

3.3 Engenharia de Variáveis e Encoding
Binarização: A maioria das variáveis de infraestrutura já se apresentava em formato binário (0 e 1), o que é ideal para modelos de árvores.
Variável Alvo (Target): A taxa de abandono foi transformada em uma variável categórica binária. Escolas com taxas acima da média foram classificadas como 1 (Alto Risco) e abaixo da média como 0 (Baixo Risco).
Categorização: Variáveis de localização (como códigos de UF) foram mantidas como identificadores numéricos, permitindo ao modelo captar nuances regionais sem a necessidade de One-Hot Encoding complexo, já que o XGBoost lida bem com variáveis numéricas que representam categorias.

3.4 Normalização e Padronização
Decisão: Não foi aplicada normalização de escala (como MinMaxScaler ou StandardScaler).
Justificativa: O modelo escolhido (XGBoost) é baseado em árvores de decisão. Ao contrário de modelos de regressão linear ou redes neurais, algoritmos de boosting são invariantes à escala, ou seja, o resultado não é afetado pela magnitude dos números, o que simplifica o pipeline e mantém a interpretaabilidade dos dados originais.

4. Análise Exploratória de Dados (EDA)
A análise exploratória buscou compreender o balanceamento dos dados de evasão e investigar como a taxa de abandono se comporta em relação à distorção idade-série (TDI) e aos índices socioeconômicos (INSE).

4.1. Principais Variáveis de Impacto
Através da análise de correlação, identificamos que a evasão é influenciada por um conjunto de fatores sociais e de trajetória escolar:
-Nível Socioeconômico (MEDIA_INSE): Observou-se que escolas com maior nível de renda apresentam taxas de distorção idade-série menores. A vulnerabilidade social consolida-se como um preditor central para o risco de abandono.
-Distorção Idade-Série (TDI): Esta variável apresentou a correlação mais forte com a evasão. Escolas com altos índices de alunos fora da idade adequada tendem a apresentar taxas de abandono significativamente superiores à média.
-Infraestrutura (Laboratórios e Equipamentos): Diferente da hipótese inicial, a ausência de laboratórios de informática e ciências não se mostrou um indicador determinante de desengajamento escolar nesta base, apresentando baixa correlação na matriz de análise.

4.2. Visualização de Destaque: Evasão x Distorção 
![Gráfico](<Figures/Violinplot - Evasão escolar x Distorção idade-série.png>)
A análise do gráfico de violino revela que escolas com taxa de evasão abaixo da média possuem uma concentração de distorção idade-série muito menor, com um pico em torno de 10%. Já nas escolas com evasão acima da média, a distribuição é mais dispersa e deslocada para cima, com uma quantidade expressiva de escolas superando os 20% de distorção.

Insight Real: A infraestrutura, isoladamente, não é suficiente para explicar o fenômeno da evasão no modelo. Os fatores que realmente ancoram a previsão de risco são o contexto socioeconômico (INSE) e o histórico de atraso escolar do aluno (TDI).

5. Modelagem
Esta etapa descreve a construção do modelo inteligente capaz de identificar o risco de evasão escolar.

5.1 Escolha do Algoritmo
O modelo selecionado para este projeto foi o XGBoost (Extreme Gradient Boosting). A escolha fundamenta-se nos seguintes pontos:
Robustez: É um algoritmo de Ensemble que combina múltiplas árvores de decisão para reduzir erros e melhorar a precisão.
Flexibilidade: Lida nativamente com dados esparsos e diferentes escalas de variáveis (como os índices numéricos do INSE e os dados binários de infraestrutura).
Performance: Em problemas de classificação social e educacional, o XGBoost tende a superar modelos lineares simples devido à sua capacidade de identificar padrões complexos entre as variáveis.

5.2 Estratégia de Treino e Teste
Para garantir a máxima integridade dos resultados e evitar o overfitting (quando o modelo decora os dados), adotamos uma divisão em três etapas:
Treino (60%): Utilizado para o aprendizado dos padrões pelo algoritmo.
Validação (20%): Utilizado para o ajuste de hiperparâmetros e monitoramento do desempenho durante o desenvolvimento.
Teste (20%): Conjunto de dados "inédito" para o modelo, utilizado apenas para a avaliação final e obtenção das métricas reais de performance.

5.3 Métricas Utilizadas
Em projetos de impacto social como a evasão escolar, as métricas devem ser escolhidas com base no custo do erro:
Recall (Sensibilidade): Foi a nossa métrica prioritária. O objetivo é garantir que o modelo identifique o máximo possível de escolas em risco (Classe 1). Um alto recall minimiza os Falsos Negativos (escolas que precisam de ajuda, mas o modelo diz que estão bem).

5.4 Desempenho do Modelo
O modelo alcançou um Recall de 0.80 para a classe de interesse. Isso significa que, a cada 10 escolas que realmente enfrentam alta evasão, o modelo é capaz de sinalizar corretamente 8 delas.

6. Resultados
Nesta seção, avaliamos o desempenho final do modelo e como seus resultados se traduzem em utilidade para o cenário educacional.

6.1 Performance das Métricas
Após o ajuste fino no conjunto de validação, o modelo XGBoost apresentou os seguintes resultados consolidados no conjunto de teste:
- Recall (Classe 1): 0.80 – O modelo identifica com sucesso 80% das escolas em situação crítica.
- Acurácia Global: 0.72 – O modelo classifica corretamente 7 em cada 10 escolas no panorama geral.
- Precisão (Classe 1): 0.58 – Indica que, das escolas sinalizadas como "em risco", 58% realmente apresentam taxas de evasão acima da média.

6.2 Comparação e Justificativa da Métrica
Durante o desenvolvimento, observou-se o equilíbrio entre Precisão e Recall. A decisão estratégica foi priorizar o Recall.
A escolha do Recall como métrica principal reflete a prioridade social do projeto. No cenário da educação pública, o custo social de um 'Falso Negativo' (não identificar uma escola em risco) é incomensuravelmente maior do que o custo administrativo de um 'Falso Positivo' (investigar uma escola que apresenta indicadores críticos, mas mantém seus alunos).

6.3 Classification Report
Os resultados obtidos no conjunto de teste foram:

             precision    recall  f1-score   support

        0       0.85      0.68      0.75      2514
        1       0.58      0.80      0.67      1439

 accuracy                           0.72      3953

6.4 Impacto Prático do Projeto
A utilização deste modelo permite que gestores educacionais saiam de uma postura reativa para uma postura proativa:
Otimização de Recursos: Em vez de distribuir recursos de forma uniforme, o governo pode priorizar as unidades sinalizadas pelo modelo (as 80% capturadas pelo Recall).
Foco em Causas Raiz: O modelo confirma que a infraestrutura, embora importante, deve ser trabalhada em conjunto com o combate à distorção idade-série e o suporte socioeconômico.

7. Conclusões
O projeto atingiu seu objetivo de desenvolver uma ferramenta preditiva para o monitoramento do abandono escolar, transformando dados brutos do Censo Escolar em inteligência para políticas públicas.

7.1 O modelo resolve o problema?
Embora o abandono escolar seja um fenômeno multifatorial, o modelo conseguiu filtrar, entre centenas de variáveis, aquelas que realmente possuem poder preditivo. Com um Recall de 0.80, a solução atende ao requisito de um sistema de alerta precoce, sendo capaz de identificar a grande maioria das escolas que necessitam de intervenção antes que a evasão se consolide.

7.2 O que funcionou bem?
XGBoost: O algoritmo provou-se ideal para a natureza dos dados (binários e numéricos), lidando bem com a complexidade das carências de infraestrutura.
A Estratégia 3:1:1: A divisão rigorosa dos dados garantiu que os resultados apresentados sejam honestos e não fruto de um "decoramento" (overfitting) do modelo.
Foco no Social: A inclusão do INSE e da Distorção Idade-Série foi o diferencial que trouxe a performance do modelo para o patamar de 80% de acerto na classe crítica.

7.3 O que pode melhorar?
Dados de Localização: A inclusão de variáveis de contexto regional (como IDH do município ou distância da escola para centros urbanos) poderia refinar a precisão do modelo.
Histórico Temporal: Utilizar dados de anos anteriores como lags (atrasos) ajudaria o modelo a entender a tendência de queda ou subida da evasão de cada escola especificamente.
Balanceamento: Testar técnicas de sobreamostragem (como SMOTE) poderia ajudar a subir a precisão sem sacrificar tanto o recall.

7.4 Aplicações Práticas
O modelo está pronto para ser utilizado como suporte à decisão em secretarias de educação:
Priorização de Busca Ativa: Direcionar assistentes sociais e equipes pedagógicas para as escolas sinalizadas pelo modelo.
Alocação de Verbas: Priorizar investimentos de infraestrutura em escolas que, além da carência física, já apresentam distorção idade-série elevada.
Monitoramento em Tempo Real: Uma vez alimentado com dados atualizados, o modelo pode gerar um "dashboard de risco" para o acompanhamento anual das unidades escolares.