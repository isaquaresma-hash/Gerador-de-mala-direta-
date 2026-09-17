import streamlit as st
import pandas as pd
from io import BytesIO
import base64
import re
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter

# Configuração da página do Streamlit em largura total
st.set_page_config(page_title="Gerador de Mala Direta", layout="wide")

# ==============================================================================
# 🔒 SISTEMA DE AUTENTICAÇÃO E CONTROLE DE ACESSO
# ==============================================================================
USUARIOS_AUTORIZADOS = {
    "sueli.rodrigues@fnp.org.br": "SenhaForte",
    "joao.oliveira@fnp.org.br": "SenhaForte",
    "isa.quaresma@fnp.org.br": "SenhaForte",
    "jailma.sousa@fnp.org.br": "SenhaForte",
    "amanda.anjos@fnp.org.br": "SenhaForte"
}

def validar_login():
    """Valida o e-mail e a senha digitados."""
    usuario = st.session_state.get("input_email", "").strip().lower()
    senha = st.session_state.get("input_password", "")

    if usuario in USUARIOS_AUTORIZADOS and USUARIOS_AUTORIZADOS[usuario] == senha:
        st.session_state["autenticado"] = True
        st.session_state["usuario_logado"] = usuario
        del st.session_state["input_password"]
    else:
        st.session_state["autenticado"] = False
        st.error("⚠️ E-mail ou senha incorretos. Acesso negado.")

def tela_login():
    """Desenha o formulário de login centralizado."""
    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        st.markdown("""
        <div style="background-color: #143621; padding: 25px; border-radius: 10px; border: 1px solid #386646; margin-top: 50px;">
            <h2 style="color: white; text-align: center; margin-bottom: 15px;">🔒 Acesso Restrito</h2>
            <p style="color: white; text-align: center; font-size: 14px;">Esta aplicação contém dados sensíveis. Por favor, identifique-se para continuar.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.text_input("E-mail corporativo:", key="input_email")
        st.text_input("Senha:", type="password", key="input_password")
        st.button("Entrar no Sistema", on_click=validar_login, use_container_width=True)

if "autenticado" not in st.session_state:
    st.session_state["autenticado"] = False

if not st.session_state["autenticado"]:
    tela_login()
    st.stop()

# ==============================================================================
# 🎨 ESTILIZAÇÃO E APLICAÇÃO PRINCIPAL
# ==============================================================================

def carregar_configuracao_estilo(caminho_imagem):
    try:
        with open(caminho_imagem, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        
        css_fundo_e_texto = f"""
        <style>
        header[data-testid="stHeader"] {{
            background-color: transparent !important;
            z-index: 1;
        }}
        .block-container {{
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
        }}
        .titulo-personalizado {{
            font-size: 2rem !important;
            font-weight: bold;
            color: white !important;
            text-align: center !important;
            margin-top: 10px !important;
            margin-bottom: 15px !important;
            width: 100%;
            display: block;
        }}
        .user-header-box {{
            margin-top: 10px !important;
            text-align: right;
        }}
        .stApp {{
            background-image: url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-position: top center;
            background-repeat: no-repeat;
            background-attachment: scroll;
            background-color: #1a3323;
        }}
        .filter-header-badge {{
            background-color: #143621;
            color: #ffffff !important;
            padding: 8px 16px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 15px;
            display: inline-block;
            margin-bottom: 12px;
            border: 1px solid #235234;
        }}
        .filter-label-card {{
            background-color: #2a4e36;
            color: #ffffff !important;
            padding: 6px 12px;
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
            font-weight: bold;
            font-size: 14px;
            margin-bottom: 0px;
            border: 1px solid #386646;
        }}
        .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp label {{
            color: white !important;
        }}
        div[data-testid="stExpander"] {{
            background-color: #143621 !important;
            border: 1px solid #386646 !important;
            border-radius: 6px !important;
            color: #ffffff !important;
        }}
        div[data-testid="stExpander"] * {{
            color: #ffffff !important;
        }}
        .stButton > button {{
            background-color: #2a4e36 !important;
            color: #ffffff !important;
            border: 1px solid #386646 !important;
            border-radius: 6px !important;
            font-weight: bold !important;
            padding: 0.4rem 1rem !important;
        }}
        .stButton > button:hover {{
            background-color: #143621 !important;
            color: #ffffff !important;
            border-color: #ffffff !important;
        }}
        .stMultiSelect, .stSelectbox {{
            color: #000000 !important;
        }}
        div[data-baseweb="select"] span {{
            color: #000000 !important;
        }}
        span[data-baseweb="tag"], div[data-baseweb="tag"], span[class*="st-"] {{
            background-color: #2a4e36 !important;
            border: 1px solid #386646 !important;
            border-radius: 4px !important;
        }}
        span[data-baseweb="tag"] span, div[data-baseweb="tag"] span {{
            color: #ffffff !important;
        }}
        span[data-baseweb="tag"] svg, div[data-baseweb="tag"] svg {{
            fill: #ffffff !important;
            color: #ffffff !important;
        }}
        div.stDownloadButton > button {{
            margin-top: 1rem;
            padding: 0.6rem 1.5rem !important;
            font-size: 1rem !important;
            font-weight: bold !important;
            background-color: #2a4e36 !important;
            color: #ffffff !important;
            border: 1px solid #386646 !important;
            border-radius: 6px !important;
        }}
        div.stDownloadButton > button:hover {{
            background-color: #143621 !important;
            border-color: #ffffff !important;
        }}
        </style>
        """
        st.markdown(css_fundo_e_texto, unsafe_allow_html=True)
    except Exception as e:
        st.warning(f"Não foi possível carregar o estilo de fundo: {e}")

carregar_configuracao_estilo("fundo do maleiro.png")

# Layout de cabeçalho
col_head1, col_head2, col_head3 = st.columns([2, 6, 2])
with col_head1:
    st.write("")
with col_head2:
    st.markdown('<div class="titulo-personalizado">📊 Gerador de Mala Direta</div>', unsafe_allow_html=True)
with col_head3:
    st.markdown('<div class="user-header-box">', unsafe_allow_html=True)
    st.write(f"👤 **{st.session_state.get('usuario_logado', '')}**")
    if st.button("🚪 Sair"):
        st.session_state["autenticado"] = False
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

@st.cache_data
def carregar_dados():
    df = pd.read_excel("sua_planilha.xlsx", header=0)
    # Renomeia a coluna mantendo a estrutura exata do banco de dados
    df.columns = [
        "Receita corrente liquida 2025" if "receita corrente liquida 2023" in str(col).strip().lower() 
        else str(col).strip() 
        for col in df.columns
    ]
    return df

try:
    df_original = carregar_dados()
    
    # Mapeamento dinâmico das colunas de filtro
    coluna_situacao = "Situação do Município" if "Situação do Município" in df_original.columns else (df_original.columns[2] if len(df_original.columns) > 2 else None)
    coluna_porte = "Tipo" if "Tipo" in df_original.columns else (df_original.columns[1] if len(df_original.columns) > 1 else None)
    coluna_ranking = "Ranking" if "Ranking" in df_original.columns else (df_original.columns[19] if len(df_original.columns) > 19 else None)
    coluna_uf = "UF" if "UF" in df_original.columns else (df_original.columns[6] if len(df_original.columns) > 6 else None)
    coluna_municipio = "Muncípio" if "Muncípio" in df_original.columns else ("Município" if "Município" in df_original.columns else (df_original.columns[7] if len(df_original.columns) > 7 else None))

    colunas_principais_filtros = [col for col in [coluna_situacao, coluna_porte, coluna_ranking, coluna_uf, coluna_municipio] if col and col in df_original.columns]

    def normalizar(texto):
        if pd.isna(texto):
            return ""
        return str(texto).strip().lower()

    def obter_opcoes_limpas(df, coluna):
        if not coluna or coluna not in df.columns:
            return ["Selecionar Todos"]
        valores_brutos = df[coluna].dropna().astype(str).str.strip().tolist()
        valores_formatados = sorted(list(set(v.title() for v in valores_brutos if v)))
        return ["Selecionar Todos"] + valores_formatados

    def tratar_item_ranking(valor):
        if pd.isna(valor):
            return ""
        val_str = str(valor).strip()
        try:
            val_float = float(val_str.replace(',', '.'))
            if 0 < val_float <= 1:
                return f"{int(round(val_float * 100))}%"
            elif val_float > 1:
                return f"{int(round(val_float))}%"
        except ValueError:
            pass
        return val_str

    def chave_ordenacao_ranking(item):
        m = re.match(r"^(\d+)%$", str(item))
        if m:
            return (0, int(m.group(1)))
        return (1, str(item))

    if coluna_ranking and coluna_ranking in df_original.columns:
        df_original[coluna_ranking] = df_original[coluna_ranking].apply(tratar_item_ranking)

    # --- BARRA DE FILTROS DINÂMICOS ---
    st.markdown('<div class="filter-header-badge">🔍 Consulta e Filtros</div>', unsafe_allow_html=True)

    c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 1.2])

    df_filtrado = df_original.copy()

    # 1. Situação
    with c1:
        st.markdown('<div class="filter-label-card">1. Situação (Filiação)</div>', unsafe_allow_html=True)
        if coluna_situacao and coluna_situacao in df_original.columns:
            opcoes_sit = obter_opcoes_limpas(df_filtrado, coluna_situacao)
            sel_sit = st.selectbox("Selecione a Situação:", options=opcoes_sit, key="sb_sit")
            if sel_sit != "Selecionar Todos":
                df_filtrado = df_filtrado[df_filtrado[coluna_situacao].apply(normalizar) == normalizar(sel_sit)]

    # 2. Porte
    with c2:
        st.markdown('<div class="filter-label-card">2. Porte</div>', unsafe_allow_html=True)
        if coluna_porte and coluna_porte in df_original.columns:
            opcoes_porte = obter_opcoes_limpas(df_filtrado, coluna_porte)
            sel_porte = st.selectbox("Selecione o Porte:", options=opcoes_porte, key="sb_porte")
            if sel_porte != "Selecionar Todos":
                df_filtrado = df_filtrado[df_filtrado[coluna_porte].apply(normalizar) == normalizar(sel_porte)]

    # 3. Ranking
    with c3:
        st.markdown('<div class="filter-label-card">3. Ranking</div>', unsafe_allow_html=True)
        if coluna_ranking and coluna_ranking in df_original.columns:
            valores_ranking = [v for v in df_filtrado[coluna_ranking].dropna().unique().tolist() if str(v).strip()]
            valores_ordenados = sorted(valores_ranking, key=chave_ordenacao_ranking)
            opcoes_rank = ["Selecionar Todos"] + valores_ordenados
            sel_rank = st.selectbox("Selecione o Ranking:", options=opcoes_rank, key="sb_rank")
            if sel_rank != "Selecionar Todos":
                df_filtrado = df_filtrado[df_filtrado[coluna_ranking].apply(normalizar) == normalizar(sel_rank)]

    # 4. Estado (UF)
    with c4:
        st.markdown('<div class="filter-label-card">4. Estado (UF)</div>', unsafe_allow_html=True)
        if coluna_uf and coluna_uf in df_original.columns:
            opcoes_uf = ["Selecionar Todos"] + sorted([v for v in df_filtrado[coluna_uf].dropna().astype(str).str.strip().str.upper().unique().tolist() if v])
            sel_uf = st.selectbox("Selecione a UF:", options=opcoes_uf, key="sb_uf")
            if sel_uf != "Selecionar Todos":
                df_filtrado = df_filtrado[df_filtrado[coluna_uf].apply(normalizar) == normalizar(sel_uf)]

    # 5. Município
    with c5:
        st.markdown('<div class="filter-label-card">5. Município(s)</div>', unsafe_allow_html=True)
        if coluna_municipio and coluna_municipio in df_original.columns:
            opcoes_mun = ["Selecionar Todos"] + sorted([v for v in df_filtrado[coluna_municipio].dropna().astype(str).str.strip().unique().tolist() if v])
            sel_mun = st.selectbox("Escolha o Município:", options=opcoes_mun, key="sb_mun")
            if sel_mun != "Selecionar Todos":
                df_filtrado = df_filtrado[df_filtrado[coluna_municipio].apply(normalizar) == normalizar(sel_mun)]

    st.markdown("<br>", unsafe_allow_html=True)

    # --- SELEÇÃO DE COLUNAS PARA EXPORTAÇÃO ---
    st.markdown('<div class="filter-header-badge">📋 Seleção de Colunas para Exportação</div>', unsafe_allow_html=True)
    
    with st.expander("ℹ️ Entenda as colunas de Tratamento (Clique para expandir)"):
        st.markdown("""
        * **Tratamento 1**: Forma de vocativo formal direcionado à autoridade (ex: *Exmo(a). Sr(a).*).
        * **Tratamento 2**: Nome do cargo ou título oficial completo (ex: *Prefeito(a) Municipal*).
        * **Tratamento 3**: Formato de pronome direto/saudação personalizada usada para correspondência da Mala Direta (ex: *Prefeito(a)* / *Senhor(a) Prefeito(a)*).
        """)

    colunas_para_remover_do_multiselect = [col.lower() for col in colunas_principais_filtros]

    colunas_exportaveis = [
        col for col in df_original.columns 
        if "valor 2027" not in str(col).strip().lower() 
        and str(col).strip().lower() not in colunas_para_remover_do_multiselect
    ]

    if "ms_cols" not in st.session_state:
        st.session_state["ms_cols"] = colunas_exportaveis
    else:
        st.session_state["ms_cols"] = [col for col in st.session_state["ms_cols"] if col in colunas_exportaveis]

    btn_col1, btn_col2, _ = st.columns([1.5, 1.5, 5])

    with btn_col1:
        if st.button("Marcar Todas"):
            st.session_state["ms_cols"] = colunas_exportaveis
            st.rerun()

    with btn_col2:
        if st.button("Desmarcar Todas"):
            st.session_state["ms_cols"] = []
            st.rerun()

    colunas_selecionadas = st.multiselect(
        "Escolha as colunas desejadas para compor o Excel:",
        options=colunas_exportaveis,
        key="ms_cols"
    )

    # --- PROCESSAMENTO E EXPORTAÇÃO ---
    conjunto_colunas = set(colunas_selecionadas).union(set(colunas_principais_filtros))
    todas_colunas_finais = [c for c in df_original.columns if c in conjunto_colunas]

    if todas_colunas_finais and len(df_filtrado) > 0:
        df_exportar = df_filtrado[todas_colunas_finais]

        buffer = BytesIO()
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            df_exportar.to_excel(writer, index=False, sheet_name='Mala Direta')
            
            workbook = writer.book
            worksheet = writer.sheets['Mala Direta']
            
            header_fill = PatternFill(start_color="143621", end_color="143621", fill_type="solid")
            header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
            
            for col_num, col_name in enumerate(todas_colunas_finais, 1):
                col_letter = get_column_letter(col_num)
                cell = worksheet.cell(row=1, column=col_num)
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center", vertical="center")
                
                nome_col_lower = str(col_name).lower()
                
                # REGRAS EXATAS DE FORMATAÇÃO DE MOEDA:
                # 1. Aplica "R$" APENAS para colunas de moeda como "per capita", "contribuição", etc.
                # 2. Mantém "Receita corrente liquida 2025" como número decimal simples (sem R$).
                is_moeda_com_cifrao = ("per capita" in nome_col_lower or "contribuição" in nome_col_lower)
                is_numero_decimal = ("receita corrente liquida" in nome_col_lower)
                
                for row_num in range(2, len(df_exportar) + 2):
                    data_cell = worksheet.cell(row=row_num, column=col_num)
                    if isinstance(data_cell.value, (int, float)):
                        if is_moeda_com_cifrao:
                            data_cell.number_format = 'R$ #,##0.00'
                        elif is_numero_decimal:
                            data_cell.number_format = '#,##0.00'

                # Largura automática das colunas
                max_len = max(
                    len(str(col_name)),
                    max([len(str(worksheet.cell(row=r, column=col_num).value or '')) for r in range(2, len(df_exportar) + 2)], default=0)
                )
                worksheet.column_dimensions[col_letter].width = max(max_len + 5, 12)

        st.write(f"📊 Registros encontrados com os filtros atuais: **{len(df_exportar)}**")
        
        st.download_button(
            label="📥 Baixar Mala Direta (.xlsx)",
            data=buffer.getvalue(),
            file_name="mala_direta_personalizada.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    elif len(df_filtrado) == 0:
        st.warning("⚠️ Nenhuma linha encontrada para a combinação de filtros selecionada. Altere ou redefina os filtros selecionados.")
    else:
        st.warning("Selecione ao menos uma coluna no campo acima para habilitar o download.")

except Exception as e:
    st.error(f"Erro ao processar a planilha. Verifique o arquivo Excel enviado. Detalhes: {e}")
