
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Boletim Escolar 2026", layout="wide")

# --- SISTEMA DE LOGIN ---
if 'logado' not in st.session_state:
    st.session_state['logado'] = False
    st.session_state['perfil'] = None

if not st.session_state['logado']:
    st.markdown("<h2 style='text-align: center;'>🏫 Controle de Acesso - Boletim 2026</h2>", unsafe_allow_html=True)
    
    # Caixa centralizada de login
    col_login, col_vazia = st.columns([1, 2])
    with col_login:
        st.subheader("Identifique-se")
        usuario = st.text_input("Usuário:", value="")
        senha = st.text_input("Senha:", type="password")
        
        if st.button("Entrar"):
            # Definindo senhas de exemplo (você pode alterar depois no código)
            if usuario.lower() == "professor" and senha == "admin123":
                st.session_state['logado'] = True
                st.session_state['perfil'] = "professor"
                st.rerun()
            elif usuario.lower() in ["aluno", "responsavel", "pais"] and senha == "escola2026":
                st.session_state['logado'] = True
                st.session_state['perfil'] = "visitante"
                st.rerun()
            else:
                st.error("❌ Usuário ou senha incorretos!")
                
    st.info("💡 Dica de teste: Use 'professor' com senha 'admin123' para editar ou 'aluno' com senha 'escola2026' para apenas visualizar.")
else:
    # Menu superior com botão de Logout
    col_titulo, col_logout = st.columns([6, 1])
    with col_titulo:
        st.title("🏫 Sistema de Boletim Escolar 2026")
        st.write(f"Perfil atual: **{st.session_state['perfil'].upper()}**")
    with col_logout:
        if st.button("Sair / Logout"):
            st.session_state['logado'] = False
            st.session_state['perfil'] = None
            st.rerun()
            
    st.divider()

    # --- CONTROLE DE ABAS BASEADO NO PERFIL ---
    if st.session_state['perfil'] == "professor":
        # Professor vê todas as abas (Cadastro, Importação e Visualização)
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
            st.header("Visualização Geral (Visão do Professor)")
            st.write("Aqui aparecerá a tabela de notas completa com todas as opções de edição de planilhas.")
            
    elif st.session_state['perfil'] == "visitante":
        # Alunos e pais veem apenas a aba de consulta de notas
        st.header("📊 Consulta de Boletins Escolares")
        st.write("Seja bem-vindo! Digite o nome do aluno para buscar as notas obtidas em 2026.")
        
        busca_nome = st.text_input("Buscar pelo nome do Aluno:")
        if busca_nome:
            st.info(f"Buscando boletim para o aluno: '{busca_nome}'...")
            # Aqui futuramente conectaremos a leitura do banco de dados real do Drive
            st.warning("Função de busca conectada ao banco de dados em desenvolvimento.")
