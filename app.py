import pandas as pd
import streamlit as st
import mlflow

@st.cache_resource(ttl='1day')
def load_model():
    mlflow.set_tracking_uri("http://127.0.0.1:5000")
    models =[i for i in  mlflow.search_registered_models() if i.name=="salario-model"]
    last_version = max([int(i.version) for i in models[0].latest_versions])
    model = mlflow.sklearn.load_model(f"models:///salario-model/{last_version}")
    return model

model = load_model()

data_template = pd.read_csv("data/template.csv")

st.set_page_config(layout="wide")
st.markdown("# 💰 Data Salary")
st.subheader("🖥️🧠 Análise de faixa salarial utilizado machine learning  ")



col1, col2, col3 = st.columns(3)

with col1:
    idade = st.number_input("Idade",
                            min_value=data_template["idade"].min(),
                            max_value=100, placeholder=0, help="Idade Mínima 18 anos.\n\nIdade Máxima 100 anos.")
    
    genero = st.selectbox("Gênero", 
                          options=data_template["genero"].unique(), placeholder="Selecione o Gênero...", index=None)

    pcd = st.selectbox("PCD",
                       options=data_template["pcd"].unique(), placeholder="Selecione o se é PCD...", index=None)
    
    ufs = data_template["ufOndeMora"].sort_values().unique().tolist()
    uf = st.selectbox("UF", options=ufs, placeholder="Selecione a UF...", index=None)

with col2:
    cargos = data_template["cargoAtual"].sort_values().unique().tolist()
    cargo = st.selectbox("Cargo Atual", options=cargos, placeholder="Selecione o Cargo...", index=None)

    niveis = data_template["nivel"].sort_values().unique().tolist()
    nivel = st.selectbox("Nível",options=niveis, placeholder="Selecione o Nível...", index=None)

with col3:
    tempo_dados = data_template["tempoDeExperienciaEmDados"].sort_values().unique().tolist()
    tempo_exp_dados = st.selectbox("Tempo de Exp. em Dados", options=tempo_dados, placeholder="Selecione o Tempo...", index=None)

    tempo_ti = data_template["tempoDeExperienciaEmTi"].sort_values().unique().tolist()
    tempo_exp_ti = st.selectbox("Tempo de Exp. em TI", options=tempo_ti, placeholder="Selecione o Tempo...", index=None)



ok = st.button("Calcular Salário")

if ok:
    campos_obrigatorios = {
        "Idade": idade,
        "Gênero": genero,
        "PCD": pcd,
        "UF": uf,
        "Cargo Atual": cargo,
        "Nível": nivel,
        "Tempo Exp. Dados": tempo_exp_dados,
        "Tempo Exp. TI": tempo_exp_ti,
    }

    campos_faltando = [campo for campo, valor in campos_obrigatorios.items() if valor in (None, "", 0)]

    if campos_faltando:
        st.error(f"⚠️ Preencha todos os campos antes de calcular! Campos faltando: **{', '.join(campos_faltando)}**")
    else:
        try:
            # Monta o DataFrame para o modelo
            data = pd.DataFrame([{
                "idade": idade,
                "genero": genero,
                "pcd": pcd,
                "ufOndeMora": uf,
                "cargoAtual": cargo,
                "nivel": nivel,
                "tempoDeExperienciaEmDados": tempo_exp_dados,
                "tempoDeExperienciaEmTi": tempo_exp_ti,
            }])

            # Faz a predição
            salario = model.predict(data[model.feature_names_in_])[0]
            salario = salario.split("- ")[-1]
            st.success(f"💰 Sua faixa salarial: `{salario}`")
        except Exception as e:
            st.error(f"❌ Ocorreu um erro ao calcular o salário: {e}")
