
import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Sistema de Boletim Flexível", layout="wide")

# --- CAMINHOS DOS ARQUIVOS DE DADOS ---
ARQUIVO_ALUNOS = 'alunos_v2.csv'
ARQUIVO_NOTAS = 'notas_v2.csv'
ARQUIVO_TURMAS = 'turmas_v2.csv'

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
        # Criando a estrutura padrão com nomes de avaliações customizáveis
        df_turmas = pd.DataFrame([
            {
                'turma_id': 'arte_5_a', 
                'nome_turma': '5º Ano A - Arte', 
                'tipo_disciplina': 'Arte', 
                'label_n1': 'Atividade Prática 1', 
                'label_n2': 'Atividade Prática 2', 
                'label_n3': 'Participação', 
                'label_n4': 'Portfólio', 
                'label_rec': 'Recuperação'
            },
            {
                'turma_id': 'ti_7_a', 
                'nome_turma': '7º Ano A - Tecnologia e Inovação', 
                'tipo_disciplina': 'TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO', 
                'label_n1': 'Prova Mensal', 
                'label_n2': 'Trabalho de Programação', 
                'label_n3': 'Exercícios em Aula', 
                'label_n4': 'Projeto Final', 
                'label_rec': 'Recuperação Final'
            }
        ])
        df_turmas.to_csv(ARQUIVO_TURMAS, index=False)
        
    return df_alunos, df_notas, df_turmas

def salvar_dados(df_alunos, df_notas, df_turmas):
    df_alunos.to_csv(ARQUIVO_ALUNOS, index=False)
    df_notas.to_csv(ARQUIVO_NOTAS, index=False)
    df_turmas.to_csv(ARQUIVO_TURMAS, index=False)

# Inicializa os dados
df_alunos, df_notas, df_turmas = carregar_dados()

# --- SISTEMA DE LOGIN ---
if 'logado' not in st.session_state:
    st.session_state['logado'] = False
    st.session_state['perfil'] = None

if not st.session_state['logado']:
    st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>🏫 Controle de Acesso - Boletim Integrado</h2>", unsafe_allow_html=True)
    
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
else:
    # Menu Superior
    col_titulo, col_logout = st.columns([5, 1])
    with col_titulo:
        st.title("🏫 Sistema de Notas Customizáveis")
        st.write(f"Perfil atual: **{st.session_state['perfil'].upper()}**")
    with col_logout:
        if st.button("Sair / Logout", use_container_width=True):
            st.session_state['logado'] = False
            st.session_state['perfil'] = None
            st.rerun()
            
    st.divider()
    
    # --- FLUXO DO PROFESSOR (ACESSO ADMINISTRATIVO) ---
    if st.session_state['perfil'] == "professor":
        aba1, aba2, aba3, aba4 = st.tabs([
            "📝 Lançar Notas", 
            "⚙️ Configurar Turmas e Avaliações", 
            "📂 Importar Alunos por CSV", 
            "📊 Visualizar Banco de Dados"
        ])
        
        with aba1:
            st.header("📝 Ficha de Lançamento de Notas")
            
            nome_aluno = st.text_input("Nome Completo do Aluno:", placeholder="Ex: Carlos Eduardo da Silva")
            escola = st.text_input("Nome da Escola:", value="Escola Estadual de SP")
            ano_letivo = st.text_input("Ano Letivo:", value="2026")
            
            opcoes_turma = df_turmas['nome_turma'].tolist()
            turma_selecionada = st.selectbox("Selecione a Turma:", opcoes_turma)
            
            # Localiza os detalhes de nomenclatura da turma selecionada
            info_turma = df_turmas[df_turmas['nome_turma'] == turma_selecionada].iloc[0]
            turma_id = info_turma['turma_id']
            
            # Formulário de notas usando nomes customizados pela turma
            st.subheader("Lançamento de Notas Personalizado para esta Turma")
            col1, col2, col3, col4 = st.columns(4)
            n1 = col1.number_input(f"{info_turma['label_n1']}:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n2 = col2.number_input(f"{info_turma['label_n2']}:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n3 = col3.number_input(f"{info_turma['label_n3']}:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            n4 = col4.number_input(f"{info_turma['label_n4']}:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
            
            aplicar_rec = st.checkbox(f"Aplicar {info_turma['label_rec']} (Recuperação)?")
            nota_rec = None
            if aplicar_rec:
                nota_rec = st.number_input(f"Nota da {info_turma['label_rec']}:", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
                
            if st.button("Salvar Notas do Aluno", type="primary"):
                if not nome_aluno.strip():
                    st.error("❌ Digite o nome do aluno!")
                else:
                    # 1. Verifica ou cria o Aluno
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
                        
                    # 2. Calcula média final
                    media_final = (n1 + n2 + n3 + n4) / 4
                    if aplicar_rec and nota_rec is not None:
                        media_final = (media_final + nota_rec) / 2
                        
                    # 3. Salva notas
                    filtro_nota = df_notas[(df_notas['aluno_id'] == aluno_id) & (df_notas['turma_id'] == turma_id)]
                    nova_linha_nota = {
                        'aluno_id': aluno_id,
                        'turma_id': turma_id,
                        'nota_b1': n1,
                        'nota_b2': n2,
                        'nota_b3': n3,
                        'nota_b4': n4,
                        'quinta_mencao': nota_rec if aplicar_rec else None,
                        'media_final': round(media_final, 2)
                    }
                    
                    if not filtro_nota.empty:
                        idx = filtro_nota.index[0]
                        for col, val in nova_linha_nota.items():
                            df_notas.at[idx, col] = val
                    else:
                        df_notas = pd.concat([df_notas, pd.DataFrame([nova_linha_nota])], ignore_index=True)
                        
                    salvar_dados(df_alunos, df_notas, df_turmas)
                    st.success("✅ Boletim salvo com sucesso!")
                    st.rerun()
                    
        with aba2:
            st.header("⚙️ Configuração de Turmas e Títulos de Avaliação")
            st.write("Aqui você pode criar novas turmas e definir quais serão os nomes de cada uma das avaliações dela!")
            
            with st.form("nova_turma_form"):
                st.subheader("Cadastrar Nova Turma")
                novo_turma_id = st.text_input("ID único da Turma (Ex: ti_7_d):", placeholder="Evite acentos ou espaços")
                novo_nome_turma = st.text_input("Nome de Exibição da Turma:", placeholder="Ex: 7º Ano D - Tecnologia")
                nova_disciplina = st.text_input("Disciplina:", value="TECNOLOGIA INOVAÇÃO E PROGRAMAÇÃO")
                
                st.write("**Nomes personalizados das avaliações:**")
                ln1 = st.text_input("Título da Nota 1:", value="Prova 1")
                ln2 = st.text_input("Título da Nota 2:", value="Prova 2")
                ln3 = st.text_input("Título da Nota 3:", value="Trabalho")
                ln4 = st.text_input("Título da Nota 4:", value="Atividades")
                lrec = st.text_input("Título da Recuperação:", value="Recuperação")
                
                sub_nova_turma = st.form_submit_button("Criar/Atualizar Configuração da Turma")
                if sub_nova_turma:
                    if not novo_turma_id or not novo_nome_turma:
                        st.error("Preencha todos os campos obrigatórios!")
                    else:
                        nova_turma_row = {
                            'turma_id': novo_turma_id.strip(),
                            'nome_turma': novo_nome_turma.strip(),
                            'tipo_disciplina': nova_disciplina.strip(),
                            'label_n1': ln1,
                            'label_n2': ln2,
                            'label_n3': ln3,
                            'label_n4': ln4,
                            'label_rec': lrec
                        }
                        # Atualiza se já existir
                        filtro_existente = df_turmas[df_turmas['turma_id'] == novo_turma_id]
                        if not filtro_existente.empty:
                            idx = filtro_existente.index[0]
                            for col, val in nova_turma_row.items():
                                df_turmas.at[idx, col] = val
                        else:
                            df_turmas = pd.concat([df_turmas, pd.DataFrame([nova_turma_row])], ignore_index=True)
                            
                        salvar_dados(df_alunos, df_notas, df_turmas)
                        st.success("✅ Turma configurada com sucesso!")
                        st.rerun()
            
            st.subheader("Visualização das Turmas Configuradas Atualmente")
            st.dataframe(df_turmas, use_container_width=True)
            
        with aba3:
            st.header("📂 Importar Lista de Alunos por CSV")
            st.write("Envie uma planilha de alunos em formato .csv para importação em lote.")
            arquivo_carregado = st.file_uploader("Selecione o arquivo .csv:", type=['csv'])
            if arquivo_carregado is not None:
                try:
                    df_csv = pd.read_csv(arquivo_carregado)
                    if 'nome_aluno' in df_csv.columns:
                        df_alunos = pd.concat([df_alunos, df_csv], ignore_index=True).drop_duplicates(subset=['aluno_id'])
                        salvar_dados(df_alunos, df_notas, df_turmas)
                        st.success("✅ Alunos importados!")
                        st.rerun()
                except Exception as e:
                    st.error(f"Erro: {e}")
                    
        with aba4:
            st.header("📊 Tabelas do Banco de Dados")
            st.subheader("Lista de Alunos")
            st.dataframe(df_alunos, use_container_width=True)
            st.subheader("Notas Lançadas")
            st.dataframe(df_notas, use_container_width=True)
            
    # --- FLUXO DE VISITANTE (PAIS/ALUNOS) ---
    elif st.session_state['perfil'] == "visitante":
        st.header("📊 Consulta de Boletins Escolares")
        st.write("Insira o nome completo do aluno para buscar as notas correspondentes e a média final.")
        
        nome_busca = st.text_input("Nome Completo do Aluno:", placeholder="Ex: Carlos Eduardo")
        if st.button("Buscar Boletim", type="primary"):
            if not nome_busca.strip():
                st.warning("⚠️ Digite o nome do aluno!")
            else:
                filtro_aluno = df_alunos[df_alunos['nome_aluno'].str.lower().str.contains(nome_busca.strip().lower(), na=False)]
                if filtro_aluno.empty:
                    st.error("❌ Registro não encontrado.")
                else:
                    for _, row_aluno in filtro_aluno.iterrows():
                        aluno_id = row_aluno['aluno_id']
                        st.markdown(f"### 🏫 Aluno: **{row_aluno['nome_aluno']}**")
                        st.write(f"• **Escola:** {row_aluno['escola']} | **Ano Letivo:** {row_aluno['ano_letivo']}")
                        
                        filtro_notas_aluno = df_notas[df_notas['aluno_id'] == aluno_id]
                        if filtro_notas_aluno.empty:
                            st.warning("ℹ️ Notas ainda não lançadas pelo professor.")
                        else:
                            # Combina dados para achar as labels customizadas de cada turma
                            boletim_completo = pd.merge(filtro_notas_aluno, df_turmas, on='turma_id', how='left')
                            
                            for _, row_b in boletim_completo.iterrows():
                                st.markdown(f"#### Disciplina: **{row_b['tipo_disciplina']}** ({row_b['nome_turma']})")
                                
                                # Monta o boletim com os nomes de avaliação customizados desta turma específica
                                data_boletim = {
                                    'Avaliação': [
                                        row_b['label_n1'], 
                                        row_b['label_n2'], 
                                        row_b['label_n3'], 
                                        row_b['label_n4']
                                    ],
                                    'Nota': [
                                        row_b['nota_b1'], 
                                        row_b['nota_b2'], 
                                        row_b['nota_b3'], 
                                        row_b['nota_b4']
                                    ]
                                }
                                df_b_exibir = pd.DataFrame(data_boletim)
                                
                                # Se tiver recuperação, adiciona na tabela com o nome customizado
                                if pd.notna(row_b['quinta_mencao']):
                                    df_b_exibir = pd.concat([df_b_exibir, pd.DataFrame({
                                        'Avaliação': [row_b['label_rec']],
                                        'Nota': [row_b['quinta_mencao']]
                                    })], ignore_index=True)
                                    
                                st.table(df_b_exibir)
                                
                                media = row_b['media_final']
                                status = "✅ APROVADO" if media >= 6.0 else "⚠️ RECUPERAÇÃO"
                                status_color = "green" if media >= 6.0 else "red"
                                st.markdown(f"**Média Final:** {media} -> <span style='color:{status_color}; font-weight:bold;'>{status}</span>", unsafe_allow_html=True)
                        st.divider()
