import pandas as pd
import streamlit as st
import joblib

# -----------------------------
# CONFIGURAÇÃO DA PÁGINA
# -----------------------------
st.set_page_config(
    page_title="Previsão Educacional",
    page_icon="🎓",
    layout="centered"
)

# -----------------------------
# CARREGAR MODELO
# -----------------------------
modelo = joblib.load("Notebooks/modelo_importancia.pkl")

# -----------------------------
# TÍTULO
# -----------------------------
st.title("🎓 Previsão de Vulnerabilidade Educacional")

st.markdown("""
Esta ferramenta utiliza um modelo de Machine Learning para estimar o nível de
vulnerabilidade educacional de uma escola a partir de características institucionais
e indicadores educacionais.
""")

# -----------------------------
# INFORMAÇÕES DO PROJETO
# -----------------------------
with st.expander("ℹ️ Sobre esta ferramenta e como preencher os dados"):
    st.markdown("""
### Objetivo

Esta ferramenta utiliza um modelo de Machine Learning treinado com dados educacionais
para estimar o nível de vulnerabilidade de uma escola.

### Como preencher

**Estado**
- Unidade federativa onde a escola está localizada.

**Tipo de escola**
- Federal: mantida pelo governo federal.
- Estadual: mantida pelo governo estadual.
- Municipal: mantida pela prefeitura.
- Privada: instituição particular.

**Equipe administrativa**
- Indique se a escola possui profissionais administrativos.

**Docentes da EJA**
- Número de professores que atuam na Educação de Jovens e Adultos.

**Distorção idade-série**
- Baixa: poucos alunos com idade acima da esperada para a série.
- Média: situação intermediária.
- Alta: grande quantidade de alunos em atraso escolar.

**Taxa de reprovação**
- Baixa: poucos alunos reprovados.
- Média: taxa intermediária.
- Alta: elevada taxa de reprovação.

### Importante

Os resultados fornecem uma estimativa baseada nos dados informados e devem ser
interpretados como apoio à análise educacional, não como diagnóstico definitivo.
""")

# -----------------------------
# MAPAS
# -----------------------------
mapa_uf = {
    "Rondônia": 11,
    "Acre": 12,
    "Amazonas": 13,
    "Roraima": 14,
    "Pará": 15,
    "Amapá": 16,
    "Tocantins": 17,
    "Maranhão": 21,
    "Piauí": 22,
    "Ceará": 23,
    "Rio Grande do Norte": 24,
    "Paraíba": 25,
    "Pernambuco": 26,
    "Alagoas": 27,
    "Sergipe": 28,
    "Bahia": 29,
    "Minas Gerais": 31,
    "Espírito Santo": 32,
    "Rio de Janeiro": 33,
    "São Paulo": 35,
    "Paraná": 41,
    "Santa Catarina": 42,
    "Rio Grande do Sul": 43,
    "Mato Grosso do Sul": 50,
    "Mato Grosso": 51,
    "Goiás": 52,
    "Distrito Federal": 53,
}

mapa_dependencia = {
    "Federal": 1,
    "Estadual": 2,
    "Municipal": 3,
    "Privada": 4
}

map_distorcao = {
    "Baixa": 0.05,
    "Média": 0.15,
    "Alta": 0.30
}

map_reprov = {
    "Baixa": 0.05,
    "Média": 0.15,
    "Alta": 0.30
}

# -----------------------------
# FORMULÁRIO
# -----------------------------
st.header("📋 Informações da Escola")

col1, col2 = st.columns(2)

with col1:
    uf_nome = st.selectbox(
        "Estado",
        list(mapa_uf.keys()),
        help="Estado onde a escola está localizada."
    )

with col2:
    dependencia_nome = st.selectbox(
        "Tipo de escola",
        list(mapa_dependencia.keys()),
        help="Rede administrativa responsável pela escola."
    )

st.header("👥 Recursos Humanos")

col1, col2 = st.columns(2)

with col1:
    in_prof_adm = st.selectbox(
        "Possui equipe administrativa?",
        ["Sim", "Não"]
    )

with col2:
    qt_doc_eja = st.number_input(
        "Quantidade de docentes da EJA",
        min_value=0,
        step=1,
        help="Número de professores que atuam na Educação de Jovens e Adultos."
    )

st.header("📊 Indicadores Educacionais")

col1, col2 = st.columns(2)

with col1:
    distorcao_nome = st.selectbox(
        "Distorção idade-série",
        ["Baixa", "Média", "Alta"]
    )

with col2:
    reprovacao_nome = st.selectbox(
        "Taxa de reprovação",
        ["Baixa", "Média", "Alta"]
    )

# -----------------------------
# TRANSFORMAÇÕES
# -----------------------------
co_uf = mapa_uf[uf_nome]
TP_DEPENDENCIA = mapa_dependencia[dependencia_nome]
in_prof_adm = 1 if in_prof_adm == "Sim" else 0
med_cat_0 = map_distorcao[distorcao_nome]
cat_med = map_reprov[reprovacao_nome]

# -----------------------------
# RESUMO
# -----------------------------
with st.expander("📄 Resumo dos dados informados"):
    st.write(f"**Estado:** {uf_nome}")
    st.write(f"**Tipo de escola:** {dependencia_nome}")
    st.write(f"**Equipe administrativa:** {'Sim' if in_prof_adm else 'Não'}")
    st.write(f"**Docentes EJA:** {qt_doc_eja}")
    st.write(f"**Distorção idade-série:** {distorcao_nome}")
    st.write(f"**Taxa de reprovação:** {reprovacao_nome}")

# -----------------------------
# PREVISÃO
# -----------------------------
if st.button("🔍 Realizar previsão", use_container_width=True):

    entrada = [[
        med_cat_0,
        in_prof_adm,
        qt_doc_eja,
        cat_med,
        co_uf,
        TP_DEPENDENCIA
    ]]

    with st.spinner("Analisando dados da escola..."):

        resultado = modelo.predict(entrada)

        df_entrada = pd.DataFrame(
            entrada,
            columns=[
                "Distorção",
                "Equipe Adm",
                "Docentes EJA",
                "Reprovação",
                "UF",
                "Dependência"
            ]
        )

        st.subheader("Dados utilizados na previsão")
        st.dataframe(df_entrada, use_container_width=True)

        mapa_resultado = {
            0: "Baixa Vulnerabilidade",
            1: "Alta Vulnerabilidade"
        }

        classe = mapa_resultado.get(resultado[0], resultado[0])

        if resultado[0] == 1:
            st.error(f"⚠️ Classificação prevista: {classe}")
        else:
            st.success(f"✅ Classificação prevista: {classe}")

# -----------------------------
# RODAPÉ
# -----------------------------
st.divider()

st.caption("""
Modelo desenvolvido com técnicas de Machine Learning aplicadas a indicadores
educacionais. Os resultados possuem finalidade analítica e não substituem
avaliações técnicas especializadas.
""")
