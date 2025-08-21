# 💰 Data Salary — Predição de Faixa Salarial

Este projeto utiliza **Machine Learning** para estimar a **faixa salarial** de profissionais da área de tecnologia com base em informações como idade, gênero, cargo atual, nível, localização e experiência.

A aplicação web foi desenvolvida com **Streamlit** e o modelo de Machine Learning é treinado e versionado com **MLflow**.

> ℹ️ Este projeto foi desenvolvido com base em uma live do canal **[Jornada de Dados](https://www.youtube.com/@JornadaDeDados)**, ministrada por **[Teo Me Why](https://www.youtube.com/@teomewhy)**.

---

## 🚀 Funcionalidades

- 📊 **Treinamento do modelo** com dados históricos
- 🔄 **Pré-processamento automático** de variáveis categóricas
- 🧠 **Predição de faixa salarial** com **Gradient Boosting**
- 🌐 **Interface interativa** desenvolvida com **Streamlit**
- 📈 **Versionamento e rastreamento** do modelo com **MLflow**

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+**
- **Pandas** — Manipulação de dados
- **Scikit-learn** — Machine Learning
- **Feature-engine** — Imputação e codificação de variáveis
- **Streamlit** — Interface web interativa
- **MLflow** — Versionamento e rastreamento do modelo

---

## 🧠 Treinar o Modelo

Para treinar o modelo de predição de faixa salarial:
```bash
python train.py
```

> Após o treinamento, o modelo será registrado e versionado no **MLflow**.

Se desejar acompanhar o experimento pelo **MLflow**:
```bash
mlflow server --host 127.0.0.1 --port 5000
```
E acesse: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🌐 Executar a Aplicação Web

Após treinar o modelo:
```bash
streamlit run app.py
```

Acesse no navegador: [http://localhost:8501](http://localhost:8501)

---

## 🧑‍💻 Autor

Projeto baseado em aprendizado de Machine Learning e Streamlit, inspirado na live do canal **[Jornada de Dados](https://www.youtube.com/@JornadaDeDados)** ministrada por **[Teo Me Why](https://www.youtube.com/@teomewhy)**.

