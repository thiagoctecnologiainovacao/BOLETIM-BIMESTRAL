
import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Sistema de Boletim Escolar", layout="wide")

# --- CAMINHOS DOS ARQUIVOS DE DADOS ---
# Se você integrar o Google Drive no Streamlit, use o caminho da pasta compartilhada. 
# Por padrão, vamos salvar e ler na mesma pasta do repositório/servidor para funcionar perfeitamente online.
ARQUIVO_ALUNOS = 'alunos_v2.csv'
ARQUIVO_NOTAS = 'notas_v2.csv'
ARQUIVO_TURMAS = 'turmas.csv'

# --- FUNÇÕES PARA CARREGAR OS DADOS ---
def carregar_dados():
    if os.path.exists(ARQUIVO_ALUNOS):
        df_alunos = pd.read_csv(ARQUIVO_ALUNOS)
    else:
        df_alunos = pd.DataFrame(columns=['aluno_id', 'nome_aluno', 'escola', 'ano_letivo'])
        
    if os.path.exists(ARQUIVO_NOTAS):
        df_notas = pd.read_csv(ARQUIVO_NOTAS)
    else:
        df_notas = pd.DataFrame(columns=['aluno_id', 'turma_id', 'nota_b1', 'nota_b2', 'nota_b3', 'nota_b4', 'quinta_mencao', 'media_final'])
        
    if os.path.exists(ARQUIVO_TURMAS):
        df_turmas = pd.read_csv(ARQUIVO_TURMAS)
    else:
        df_turmas = pd.DataFrame([
            {'turma_id': 'arte_5_a', 'nome_turma': '5º Ano A - Arte', 'tipo_disciplina': 'Arte', 'num_notas': 2},
            {'turma_id': 'ti_7_a', 'nome_turma': '7º Ano A - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4},
            {'turma_id': 'ti_7_b', 'nome_turma': '7º Ano B - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4},
            {'turma_id': 'ti_7_c', 'nome_turma': '7º Ano C - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4},
            {'turma_id': 'ti_8_a', 'nome_turma': '8º Ano A - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4},
            {'turma_id': 'ti_8_b', 'nome_turma': '8º Ano B - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4},
            {'turma_id': 'ti_8_c', 'nome_turma': '8º Ano C - Tecnologia, Inovação e Programação', 'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 'num_notas': 4}
        ])
        
    return df_alunos, df_notas, df_turmas

def salvar_dados(df_alunos, df_notas):
    df_alunos.to_csv(ARQUIVO_ALUNOS, index=False)
    df_notas.to_csv(ARQUIVO_NOTAS, index=False)

# Inicializa os dados na sessão do Streamlit
df_alunos, df_notas, df_turmas = carregar_dados()

# --- SISTEMA DE LOGIN ---
if 'logado' not in st.session_state:
    st.session_state['logado'] = False
    st.session_state['perfil'] = None

if not st.session_state['logado']:
    st.markdown("<h2 style='text-align: center; color: #2C3E50;'>🏫 Controle de Acesso - Painel do Boletim</h2>", unsafe_allow_html=True)
    
    col_vazia1, col_login, col_vazia2 = st.columns([1, 2, 1])
    with col_login:
        st.subheader("Identifique-se para entrar")
        usuario = st.text_input("Usuário:", value="")
        senha = st.text_input("Senha:", type="password")
        
        if st.button("Entrar no Sistema", use_container_width=True):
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
                
    st.markdown("--- ")
    st.info("💡 **Dicas para Testes:**\n• **Perfil Professor (Acesso Total):** Usuário: `professor` | Senha: `admin123`\n• **Perfil Consulta (Pais/Alunos):** Usuário: `aluno` | Senha: `escola2026` ")
else:
    # Menu Superior de Informações e Logout
    col_titulo, col_logout = st.columns([5, 1])
    with col_titulo:
        st.title("🏫 Sistema de Gestão de Notas e Boletins")
        st.write(f"Usuário atual conectado: **{st.session_state['perfil'].upper()}**")
    with col_logout:
        if st.button("Sair / Logout", use_container_width=True):
            st.session_state['logado'] = False
            st.session_state['perfil'] = None
            st.rerun()
            
    st.divider()
    
    # --- FLUXO DO PROFESSOR (EDIÇÃO, CADASTRO, CONFIGURAÇÃO) ---
    if st.session_state['perfil'] == "professor":
        aba1, aba2, aba3 = st.tabs(["📝 Cadastro Manual e Notas", "📂 Importação de Alunos", "📊 Visualizar Banco de Dados"])
        
        with aba1:
            st.header("📝 Ficha de Lançamento de Notas")
            st.write("Preencha as informações do aluno e as notas para salvar ou atualizar no sistema.")
            
            # Campos dinâmicos editáveis para qualquer ano ou escola
            nome_aluno = st.text_input("Nome Completo do Aluno:", placeholder="Ex: João Silva de Souza")
            escola = st.text_input("Nome da Escola:", value="Escola Estadual de SP")
            ano_letivo = st.text_input("Ano Letivo:", value="2026")
            
            # Seleção de turma com base nas turmas cadastradas
            opcoes_turma = df_turmas['nome_turma'].tolist()
            turma_selecionada = st.selectbox("Selecione a Turma:", opcoes_turma)
            
            # Pega o ID da turma selecionada
            turma_id = df_turmas[df_turmas['nome_turma'] == turma_selecionada]['turma_id'].values[0]
            
            col1, col2, col3, col4 = st.columns(4)
            n1 = col1.number_input("Nota 1º Bimestre:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n2 = col2.number_input("Nota 2º Bimestre:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n3 = col3.number_input("Nota 3º Bimestre:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n4 = col4.number_input("Nota 4º Bimestre:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            
            aplicar_quinta = st.checkbox("Aplicar 5ª Menção (Recuperação Final)?")
            quinta_mencao = None
            if aplicar_quinta:
                quinta_mencao = st.number_input("Nota da 5ª Menção:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
                
            if st.button("Salvar Ficha do Aluno", type="primary"):
                if not nome_aluno.strip():
                    st.error("❌ Por favor, digite o nome do aluno antes de salvar!")
                else:
                    # 1. Verifica/Salva o cadastro do Aluno
                    filtro_aluno = df_alunos[df_alunos['nome_aluno'].str.lower() == nome_aluno.strip().lower()]
                    if not filtro_aluno.empty:
                        aluno_id = filtro_aluno.iloc[0]['aluno_id']
                    else:
                        aluno_id = f"aluno_{len(df_alunos) + 1}"
                        nova_linha_aluno = pd.DataFrame([{
                            'aluno_id': aluno_id,
                            'nome_aluno': nome_aluno.strip(),
                            'escola': escola,
                            'ano_letivo': ano_letivo
                        }])
                        df_alunos = pd.concat([df_alunos, nova_linha_aluno], ignore_index=True)
                        
                    # 2. Calcula a média simples / ponderada final
                    notas_lista = [n1, n2, n3, n4]
                    media_final = sum(notas_lista) / len(notas_lista)
                    
                    if aplicar_quinta and quinta_mencao is not None:
                        # Se houver recuperação, a média final é a média entre a média antiga e a recuperação
                        media_final = (media_final + quinta_mencao) / 2
                        
                    # 3. Salva ou atualiza a nota correspondente
                    filtro_nota = df_notas[(df_notas['aluno_id'] == aluno_id) & (df_notas['turma_id'] == turma_id)]
                    nova_linha_nota = {
                        'aluno_id': aluno_id,
                        'turma_id': turma_id,
                        'nota_b1': n1,
                        'nota_b2': n2,
                        'nota_b3': n3,
                        'nota_b4': n4,
                        'quinta_mencao': quinta_mencao if aplicar_quinta else None,
                        'media_final': round(media_final, 2)
                    }
                    
                    if not filtro_nota.empty:
                        idx = filtro_nota.index[0]
                        for col, val in nova_linha_nota.items():
                            df_notas.at[idx, col] = val
                    else:
                        df_notas = pd.concat([df_notas, pd.DataFrame([nova_linha_nota])], ignore_index=True)
                        
                    salvar_dados(df_alunos, df_notas)
                    st.success(f"✅ Boletim de {nome_aluno} salvo com sucesso no banco de dados!")
                    st.rerun()
                    
        with aba2:
            st.header("📂 Importar Lista de Alunos por CSV")
            st.write("Envie uma planilha de alunos em formato .csv contendo as colunas: `aluno_id`, `nome_aluno`, `escola`, `ano_letivo` para importação rápida.")
            arquivo_carregado = st.file_uploader("Selecione o arquivo .csv:", type=['csv'])
            if arquivo_carregado is not None:
                try:
                    df_csv = pd.read_csv(arquivo_carregado)
                    if 'nome_aluno' in df_csv.columns:
                        df_alunos = pd.concat([df_alunos, df_csv], ignore_index=True).drop_duplicates(subset=['aluno_id'])
                        salvar_dados(df_alunos, df_notas)
                        st.success(f"✅ {len(df_csv)} Alunos importados e salvos com sucesso!")
                        st.rerun()
                    else:
                        st.error("❌ Arquivo inválido. Certifique-se de que a planilha possui a coluna 'nome_aluno'.")
                except Exception as e:
                    st.error(f"Erro ao ler planilha: {e}")
                    
        with aba3:
            st.header("📊 Tabela Geral do Banco de Dados")
            
            st.subheader("Lista de Alunos Cadastrados")
            if not df_alunos.empty:
                st.dataframe(df_alunos, use_container_width=True)
            else:
                st.info("Nenhum aluno cadastrado ainda.")
                
            st.subheader("Histórico Completo de Notas")
            if not df_notas.empty:
                st.dataframe(df_notas, use_container_width=True)
            else:
                st.info("Nenhuma nota lançada ainda.")
                
    # --- FLUXO DOS ALUNOS/PAIS (CONSULTA DE NOTAS EXCLUSIVA) ---
    elif st.session_state['perfil'] == "visitante":
        st.header("📊 Consulta de Boletins Escolares")
        st.write("Digite o nome completo do aluno para buscar as notas correspondentes.")
        
        nome_busca = st.text_input("Nome Completo do Aluno para Busca:", placeholder="Ex: Carlos Eduardo")
        
        if st.button("Buscar Boletim", type="primary"):
            if not nome_busca.strip():
                st.warning("⚠️ Por favor, digite um nome para buscar.")
            else:
                # Procura o aluno pelo nome (ignora maiúsculas/minúsculas)
                filtro_aluno = df_alunos[df_alunos['nome_aluno'].str.lower().str.contains(nome_busca.strip().lower(), na=False)]
                
                if filtro_aluno.empty:
                    st.error(f"❌ Nenhum registro encontrado para o aluno '{nome_busca}'. Verifique a digitação ou consulte o professor responsável.")
                else:
                    # Exibe informações para cada registro encontrado
                    for _, row_aluno in filtro_aluno.iterrows():
                        aluno_id = row_aluno['aluno_id']
                        
                        st.markdown(f"### 🏫 Aluno: **{row_aluno['nome_aluno']}**")
                        st.write(f"• **Escola:** {row_aluno['escola']} | • **Ano Letivo:** {row_aluno['ano_letivo']}")
                        
                        # Procura as notas do aluno cadastrado
                        filtro_notas_aluno = df_notas[df_notas['aluno_id'] == aluno_id]
                        
                        if filtro_notas_aluno.empty:
                            st.warning("ℹ️ O cadastro deste aluno foi localizado, mas as notas ainda não foram lançadas pelo professor para nenhuma turma.")
                        else:
                            # Une as informações de Notas com as informações de Turmas
                            boletim_completo = pd.merge(filtro_notas_aluno, df_turmas, on='turma_id', how='left')
                            
                            # Seleciona e renomeia colunas para ficar legível
                            boletim_exibir = boletim_completo[[
                                'nome_turma', 'tipo_disciplina', 
                                'nota_b1', 'nota_b2', 'nota_b3', 'nota_b4', 
                                'quinta_mencao', 'media_final'
                            ]].copy()
                            
                            boletim_exibir.columns = [
                                'Turma', 'Disciplina', 
                                '1º Bimestre', '2º Bimestre', '3º Bimestre', '4º Bimestre', 
                                '5ª Menção (Recuperação)', 'Média Final'
                            ]
                            
                            # Mostra o boletim formatado em tabela
                            st.subheader("📝 Notas Detalhadas")
                            st.dataframe(boletim_exibir.style.format(precision=1), use_container_width=True)
                            
                            # Resumo das Médias Finais
                            for _, row_boletim in boletim_completo.iterrows():
                                media = row_boletim['media_final']
                                status = "✅ APROVADO" if media >= 6.0 else "⚠️ RECUPERAÇÃO / CONSELHO"
                                status_color = "green" if media >= 6.0 else "red"
                                
                                st.markdown(f"Turma **{row_boletim['nome_turma']}**: Média Final **{media}** -> <span style='color:{status_color}; font-weight:bold;'>{status}</span>", unsafe_allow_html=True)
                        st.divider()
