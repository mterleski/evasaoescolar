# Predição de Evasão Escolar usando XGBoost

## 🎓 Sistema de Alerta Precoce para Evasão Escolar

A evasão escolar é um dos principais desafios da educação brasileira. Quando um estudante abandona a escola, aumentam os riscos de exclusão social, dificuldades de inserção no mercado de trabalho e redução das oportunidades educacionais futuras.

Este projeto utiliza técnicas de **Ciência de Dados e Machine Learning** para identificar escolas públicas com maior risco de evasão escolar, permitindo que gestores educacionais atuem preventivamente antes que o problema se agrave.

A solução foi construída a partir de dados públicos do governo federal e tem como objetivo transformar grandes volumes de informações educacionais em indicadores capazes de apoiar a tomada de decisão.

## 🚀 Aplicação

Acesse a aplicação desenvolvida em Streamlit:

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ml-educational-risk.streamlit.app/)
---

## 📌 Contexto do Problema

A evasão escolar raramente acontece de forma repentina. Geralmente, ela é precedida por sinais de vulnerabilidade que podem ser observados nos dados educacionais.

Indicadores como:

* Distorção Idade-Série (TDI)
* Nível Socioeconômico (INSE)
* Taxas de rendimento
* Características da infraestrutura escolar

podem fornecer evidências importantes sobre quais escolas apresentam maior probabilidade de enfrentar problemas relacionados ao abandono escolar.

Nesse contexto, o projeto busca responder à seguinte pergunta:

> É possível utilizar dados educacionais para identificar escolas com maior risco de evasão antes que o problema aconteça em larga escala?

---

## 🎯 Objetivos do Projeto

* Construir um modelo preditivo para identificar escolas com risco elevado de evasão escolar.
* Explorar fatores associados ao abandono escolar por meio de análise de dados.
* Apoiar gestores educacionais com informações baseadas em evidências.
* Demonstrar a aplicação de Machine Learning em políticas públicas e educação.

---

## 📊 Base de Dados

Foram utilizados dados públicos disponibilizados pelo Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (INEP).

### Fontes Utilizadas

* Censo Escolar
* Indicador de Nível Socioeconômico das Escolas (INSE)
* Taxa de Distorção Idade-Série (TDI)

Os conjuntos de dados foram integrados e tratados para criar uma base única voltada à modelagem preditiva.

### Variáveis Consideradas

Entre os indicadores utilizados estão:

* Nível socioeconômico da escola
* Taxa de distorção idade-série
* Indicadores de rendimento escolar
* Informações sobre infraestrutura
* Características administrativas da unidade escolar

---

## 🔎 Principais Insights da Análise Exploratória

A análise exploratória revelou padrões importantes relacionados ao risco de evasão.

### 📈 Distorção Idade-Série (TDI)

A TDI surgiu como um dos fatores mais relevantes.

Escolas com maiores índices de evasão apresentaram, em média, taxas significativamente mais elevadas de distorção idade-série.

Esse resultado reforça evidências já discutidas na literatura educacional, que associam defasagem escolar a maiores probabilidades de abandono.

### 💰 Nível Socioeconômico (INSE)

Escolas com menor nível socioeconômico tendem a apresentar maior vulnerabilidade.

Os dados indicaram uma relação consistente entre condições socioeconômicas mais desfavoráveis e maiores taxas de evasão.

### 🏫 Infraestrutura Escolar

A infraestrutura mostrou influência no fenômeno, porém com impacto menor quando comparada aos fatores socioeconômicos e às trajetórias escolares dos estudantes.

Os resultados sugerem que melhorias estruturais são importantes, mas não suficientes para explicar isoladamente o abandono escolar.

---

## 🤖 Modelagem

### Algoritmo Utilizado

O modelo foi desenvolvido utilizando **XGBoost (Extreme Gradient Boosting)**.

A escolha ocorreu devido à sua capacidade de:

* Trabalhar bem com dados tabulares.
* Capturar relações não lineares.
* Apresentar alta performance em problemas de classificação.
* Permitir interpretação da importância das variáveis.

### Estratégia de Divisão dos Dados

Os dados foram divididos em:

* 60% Treino
* 20% Validação
* 20% Teste

Essa abordagem permitiu ajustar hiperparâmetros sem comprometer a avaliação final do modelo.

---

## 📈 Métricas de Avaliação

Em problemas sociais como evasão escolar, nem todos os erros possuem o mesmo impacto.

Por esse motivo, a métrica priorizada foi o **Recall**.

### Por que Recall?

Imagine duas escolas:

* Escola A realmente precisa de apoio, mas o modelo não a identifica.
* Escola B é sinalizada como risco, mas posteriormente verifica-se que não precisava de intervenção.

No contexto educacional, o primeiro erro tende a ser mais grave.

Deixar de identificar uma escola em situação de vulnerabilidade significa perder a oportunidade de intervenção precoce.

Por isso, o modelo foi otimizado para maximizar a identificação das escolas em risco.

---

## ✅ Resultados

### Performance Final

| Métrica                   | Resultado |
| ------------------------- | --------- |
| Recall (Escolas em Risco) | 80%       |
| Precisão                  | 58%       |
| Acurácia Geral            | 72%       |

### Interpretação dos Resultados

Em termos práticos:

* O modelo conseguiu identificar aproximadamente **8 em cada 10 escolas classificadas como risco real de evasão**.
* A maioria das escolas vulneráveis foi capturada pelo sistema.
* O modelo pode ser utilizado como ferramenta de triagem para direcionar ações preventivas e análises mais aprofundadas.

Embora existam falsos positivos, essa escolha foi deliberada para reduzir a chance de deixar escolas vulneráveis sem acompanhamento.

---

## 💡 Aplicação Prática

Uma possível aplicação desta solução seria a criação de um painel para secretarias de educação contendo:

* Ranking de escolas com maior risco de evasão.
* Indicadores que mais influenciaram cada previsão.
* Monitoramento contínuo ao longo do ano letivo.
* Apoio à priorização de recursos e programas de permanência escolar.

---

## 🛠️ Tecnologias Utilizadas

### Linguagem

* Python

### Bibliotecas

* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Matplotlib
* Seaborn

### Fonte dos Dados

* Censo Escolar
* INSE
* TDI
* Dados Abertos do INEP

---

## 📁 Estrutura do Repositório

```text
Data/
├── Raw/
│   └── Arquivos originais obtidos do INEP
│
└── Processed/
    └── Base consolidada e tratada

Notebooks/
└── Limpeza, análise exploratória e modelagem

Figures/
└── Gráficos e visualizações

relatorio.md
└── Relatório completo do projeto

requirements.txt
└── Dependências do projeto

README.md
└── Visão geral do projeto
```

---

## 🏁 Como Executar

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar a pasta do projeto

```bash
cd nome-do-projeto
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar os notebooks

Abra os notebooks disponíveis na pasta `Notebooks/` utilizando Jupyter Notebook ou VS Code.

---

## 🚀 Principais Aprendizados

Este projeto permitiu aplicar conceitos importantes de Ciência de Dados em um problema social relevante, incluindo:

* Integração de múltiplas bases governamentais.
* Engenharia e seleção de atributos.
* Análise exploratória de dados educacionais.
* Construção de modelos preditivos com XGBoost.
* Avaliação orientada ao contexto de negócio.
* Aplicação de Machine Learning para apoio à formulação de políticas públicas.
