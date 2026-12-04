
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Boletim Escolar 2026", layout="wide")

st.title("🏫 Sistema de Boletim Escolar 2026")
st.subheader("Controle de notas, turmas e fechamentos do quarto bimestre")

# Criando abas no site
aba1, aba2, aba3 = st.tabs(["📝 Cadastro Manual", "📂 Importar Arquivo", "📊 Visualizar Boletins"])

with aba1:
    st.header("Cadastro de Aluno")
    nome = st.text_input("Nome Completo do Aluno")
    escola = st.text_input("Nome da Escola", value="Escola Estadual de SP")
    ano = st.text_input("Ano Letivo", value="2026")

    col1, col2, col3, col4 = st.columns(4)
    b1 = col1.number_input("1º Bimestre", min_value=0.0, max_value=10.0, step=0.1)
    b2 = col2.number_input("2º Bimestre", min_value=0.0, max_value=10.0, step=0.1)
    b3 = col3.number_input("3º Bimestre", min_value=0.0, max_value=10.0, step=0.1)
    b4 = col4.number_input("4º Bimestre", min_value=0.0, max_value=10.0, step=0.1)

    quinta = st.number_input("5ª Menção (Se houver)", min_value=0.0, max_value=10.0, step=0.1)

    if st.button("Salvar Dados do Aluno"):
        st.success(f"Aluno {nome} salvo com sucesso no banco de dados online!")

with aba2:
    st.header("Importação de Arquivos")
    arquivo_carregado = st.file_uploader("Selecione um arquivo PDF, TXT ou Word", type=['pdf', 'txt', 'docx'])
    if arquivo_carregado is not None:
        st.info("Arquivo carregado com sucesso! Processando os dados...")

with aba3:
    st.header("Visualização Geral")
    st.write("Aqui aparecerá a tabela de notas atualizada em tempo real.")
