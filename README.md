# Predição de Evasão Escolar usando o XGBoost

## 🎓 Alerta Precoce: Predição de Evasão Escolar no Ensino Médio
Projeto de Ciência de Dados focado em identificar escolas públicas brasileiras com alto risco de abandono escolar, utilizando microdados do Censo Escolar, INSE e TDI.

## 📌 Visão Geral
A evasão escolar é um desafio crítico no Brasil. Este projeto utiliza Inteligência Artificial para identificar padrões de vulnerabilidade e fornecer um sistema de alerta para secretarias de educação, permitindo intervenções preventivas baseadas em dados.

## 📊 Principais Insights (EDA)
- Distorção Idade-Série (TDI): Um forte preditor individual. Escolas com evasão acima da média concentram taxas de distorção superiores a 20%.
- Fator Socioeconômico (INSE): Escolas com menores índices de renda apresentam trajetórias escolares mais fragmentadas.
- Infraestrutura: Embora relevante, a infraestrutura física atua como um fator complementar ao contexto social e à trajetória do aluno.

## 🚀 O Modelo (Machine Learning)
Utilizamos o algoritmo XGBoost com uma estratégia de divisão de dados de 3:1:1 (Treino, Validação e Teste).
Performance Final
Priorizamos o Recall para garantir que o máximo de escolas em risco fossem capturadas:
    Métrica                 Performance
    Recall (Classe Risco)   80%
    Acurácia Geral          72%
    Precisão (Classe Risco) 58%
Por que Recall? No contexto social, o custo de ignorar uma escola que precisa de ajuda (Falso Negativo) é muito superior ao custo de investigar uma escola que está bem (Falso Positivo).

## 🛠️ Tecnologias Utilizadas
Linguagem: Python
Bibliotecas: Pandas, NumPy, Scikit-Learn, XGBoost, Matplotlib, Seaborn
Dados: Portais de Dados Abertos (INEP/Governo Federal) <https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais/>

## 📁 Estrutura do Repositório
Data/:  Processed/: Arquivo com os dados mesclados, selecionados e pré-tratados.
        Raw/: Arquivos brutos extratídos do portal do INEP
Notebooks/: Notebooks com a limpeza, EDA e modelagem.
Figures/: Gráficos gerados durante a análise.
relatório.md: Documentação completa com justificativas e conclusões.
requirementes.txt: Lista de todas as bibliotecas e dependências necessárias para rodar o projeto (Pandas, XGBoost, etc).
README: Guia rápido de apresentação e visão geral do projeto (este arquivo).

## 🏁 Como Executar
Clone este repositório.
Certifique-se de ter o Python instalado.
Instale as dependências:
   ```bash
   pip install -r requirements.txt
