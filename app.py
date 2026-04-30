import streamlit as st
import os
import json
from io import BytesIO
from datetime import datetime
from docxtpl import DocxTemplate, RichText

st.set_page_config(
    page_title="Proanalisis v1.3",
    page_icon="📐",
    layout="wide"
)

# ============================================
# SOLUÇÃO 4: JAVASCRIPT PARA CORRIGIR O DROPDOWN
# ============================================
st.markdown("""
<script>
document.addEventListener('DOMContentLoaded', function() {
    function styleDropdowns() {
        const dropdowns = document.querySelectorAll('[data-baseweb="menu"]');
        dropdowns.forEach(dropdown => {
            dropdown.style.backgroundColor = '#1a1a2e';
            dropdown.style.border = '1px solid #2c6b96';
            dropdown.style.borderRadius = '8px';
            dropdown.style.boxShadow = '0 4px 12px rgba(0,0,0,0.3)';
            
            const options = dropdown.querySelectorAll('[role="option"]');
            options.forEach(option => {
                option.style.backgroundColor = '#1a1a2e';
                option.style.color = 'white';
                option.style.padding = '8px 16px';
                option.style.cursor = 'pointer';
                
                if (option.getAttribute('aria-selected') === 'true') {
                    option.style.backgroundColor = '#0d6e2e';
                }
                
                option.addEventListener('mouseenter', function() {
                    this.style.backgroundColor = '#2c6b96';
                    this.style.color = 'white';
                });
                option.addEventListener('mouseleave', function() {
                    if (this.getAttribute('aria-selected') === 'true') {
                        this.style.backgroundColor = '#0d6e2e';
                    } else {
                        this.style.backgroundColor = '#1a1a2e';
                    }
                    this.style.color = 'white';
                });
            });
        });
    }
    
    const observer = new MutationObserver(function(mutations) {
        styleDropdowns();
    });
    
    observer.observe(document.body, { childList: true, subtree: true });
    styleDropdowns();
});
</script>
""", unsafe_allow_html=True)

# ============================================
# CSS PERSONALIZADO
# ============================================
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #e8f0fe 0%, #d4e4fc 100%);
    }
    
    .main > div {
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        padding: 1rem;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a5276 0%, #1a3a5c 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    .stTextInput input, .stTextArea textarea, .stNumberInput input {
        background-color: white !important;
        color: #1a1a1a !important;
        border: 1px solid #c5d5e6 !important;
        border-radius: 6px !important;
    }
    
    .stSelectbox select {
        background-color: white !important;
        color: #1a1a1a !important;
        border: 1px solid #c5d5e6 !important;
        border-radius: 6px !important;
    }
    
    .stTextInput label, .stSelectbox label, .stTextArea label, .stNumberInput label {
        color: #1a5276 !important;
        font-weight: 600 !important;
    }
    
    .stButton > button {
        border-radius: 8px !important;
        font-weight: 600 !important;
        color: white !important;
        border: none !important;
    }
    
    .stButton > button[kind="primary"] {
        background-color: #0d6e2e !important;
    }
    
    .stButton > button:not([kind="primary"]) {
        background-color: #1a5276 !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .progress-wrap {
        width: 100%;
        background: #e9ecef;
        border-radius: 999px;
        height: 14px;
        overflow: hidden;
        margin: 8px 0;
    }
    
    .progress-bar {
        height: 14px;
        border-radius: 999px;
        transition: width 0.3s ease;
    }
    
    .status-badge {
        padding: 8px 12px;
        border-radius: 6px;
        margin-top: 28px;
        text-align: center;
    }
    
    div[data-baseweb="menu"] {
        background-color: #1a1a2e !important;
        border: 1px solid #2c6b96 !important;
        border-radius: 8px !important;
    }
    
    div[data-baseweb="menu"] div {
        background-color: #1a1a2e !important;
        color: white !important;
        padding: 8px 16px !important;
    }
    
    div[data-baseweb="menu"] div:hover {
        background-color: #2c6b96 !important;
        color: white !important;
    }
    
    div[data-baseweb="menu"] div[aria-selected="true"] {
        background-color: #0d6e2e !important;
        color: white !important;
    }
    
    hr {
        border-color: #c5d5e6 !important;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------
# USUÁRIOS VIA TXT
# -------------------------
def carregar_usuarios(caminho="usuarios.txt"):
    if not os.path.exists(caminho):
        st.error("Arquivo usuarios.txt não encontrado.")
        st.stop()

    usuarios = {}

    with open(caminho, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha or ";" not in linha:
                continue
            usuario, senha = linha.split(";", 1)
            usuarios[usuario.strip()] = senha.strip()

    return usuarios


def tela_login():
    st.title("📐 Proanalisis v1.3")
    st.caption("Sistema de análise urbanística e geração de parecer técnico")

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("### Acesso ao sistema")
        usuarios = carregar_usuarios()

        user = st.text_input("Usuário", key="login_user")
        senha = st.text_input("Senha", type="password", key="login_senha")

        if st.button("Entrar", use_container_width=True, key="btn_login"):
            if user in usuarios and usuarios[user] == senha:
                st.session_state["logado"] = True
                st.session_state["usuario"] = user
                st.rerun()
            else:
                st.error("Usuário ou senha inválidos.")


if "logado" not in st.session_state:
    st.session_state["logado"] = False

if not st.session_state["logado"]:
    tela_login()
    st.stop()

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title("📐 Proanalisis v1.3")
st.sidebar.write(f"👤 {st.session_state['usuario']}")

if st.sidebar.button("🚪 Sair", use_container_width=True, key="btn_sair"):
    st.session_state["logado"] = False
    st.session_state.pop("dados_antigos", None)
    st.rerun()

# -------------------------
# HISTÓRICO
# -------------------------
def get_pasta_protocolo(protocolo):
    protocolo_limpo = protocolo.replace("/", "-").strip()
    return os.path.join("dados", protocolo_limpo)

def listar_analises(protocolo):
    pasta = get_pasta_protocolo(protocolo)
    if not os.path.exists(pasta):
        return []

    arquivos = os.listdir(pasta)
    analises = [f for f in arquivos if f.startswith("AN") and f.endswith(".json")]

    def ordem(nome):
        try:
            return int(nome.replace("AN", "").replace(".json", ""))
        except ValueError:
            return 999999

    analises.sort(key=ordem)
    return analises

def carregar_ultima_analise(protocolo):
    analises = listar_analises(protocolo)
    if not analises:
        return None

    caminho = os.path.join(get_pasta_protocolo(protocolo), analises[-1])
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)

def sugerir_proxima_analise(protocolo):
    analises = listar_analises(protocolo)
    if not analises:
        return "0"

    ultima = analises[-1]
    try:
        numero = int(ultima.replace("AN", "").replace(".json", ""))
        return str(numero + 1)
    except ValueError:
        return "0"

def salvar_historico(dados, respostas, observacoes, conclusao, analista, n_analise, arquivo_docx, pendencias_manuais):
    pasta = get_pasta_protocolo(dados["protocolo"])
    os.makedirs(pasta, exist_ok=True)

    base = f"AN{n_analise}"

    registro = {
        "protocolo": dados["protocolo"],
        "n_analise": n_analise,
        "data": datetime.now().strftime("%d/%m/%Y"),
        "analista": analista,
        "usuario": st.session_state["usuario"],
        "dados": dados,
        "respostas": respostas,
        "observacoes": observacoes,
        "pendencias_manuais": pendencias_manuais,
        "conclusao": conclusao
    }

    with open(os.path.join(pasta, f"{base}.json"), "w", encoding="utf-8") as f:
        json.dump(registro, f, indent=4, ensure_ascii=False)

    with open(os.path.join(pasta, f"{base}.docx"), "wb") as f:
        f.write(arquivo_docx.getvalue())

# -------------------------
# PERGUNTAS
# -------------------------
def carregar_perguntas_txt(caminho="perguntas.txt"):
    if not os.path.exists(caminho):
        st.error("Arquivo perguntas.txt não encontrado.")
        st.stop()

    perguntas = []
    bloco = {}

    with open(caminho, "r", encoding="utf-8") as f:
        linhas = f.readlines()

    for linha in linhas:
        linha = linha.strip()

        if not linha:
            if bloco:
                perguntas.append(bloco)
                bloco = {}
            continue

        if linha.startswith("GRUPO:"):
            bloco["grupo"] = linha.replace("GRUPO:", "").strip()
        elif linha.startswith("ID:"):
            bloco["id"] = linha.replace("ID:", "").strip()
        elif linha.startswith("PERGUNTA:"):
            bloco["pergunta"] = linha.replace("PERGUNTA:", "").strip()
        elif linha.startswith("OPCOES:"):
            bloco["opcoes"] = [op.strip() for op in linha.replace("OPCOES:", "").strip().split(";")]
        elif linha.startswith("CONFORMES:"):
            bloco["conformes"] = [op.strip() for op in linha.replace("CONFORMES:", "").strip().split(";")]
        elif linha.startswith("REGRA_"):
            chave, valor = linha.split(":", 1)
            resposta = chave.replace("REGRA_", "").strip()
            bloco.setdefault("regras", {})[resposta] = {"texto": valor.strip()}

    if bloco:
        perguntas.append(bloco)

    return perguntas


def validar_ids_repetidos(perguntas):
    ids = [p.get("id", "").strip() for p in perguntas if p.get("id", "").strip()]
    return sorted({i for i in ids if ids.count(i) > 1})


perguntas = carregar_perguntas_txt("perguntas.txt")
ids_repetidos = validar_ids_repetidos(perguntas)
if ids_repetidos:
    st.error("Há IDs repetidos no perguntas.txt: " + ", ".join(ids_repetidos))
    st.stop()

# -------------------------
# FUNÇÕES
# -------------------------
def resposta_preenchida(valor):
    return valor not in ("", None, "Selecione...")

def definir_conclusao(respostas, pendencias_manuais=None):
    for p in perguntas:
        resposta = respostas.get(p["id"])
        if not resposta_preenchida(resposta):
            continue
        conformes = p.get("conformes", ["Sim", "Não se enquadra"])
        if resposta not in conformes and resposta in p.get("regras", {}):
            return "DESFAVORÁVEL"
    
    if pendencias_manuais:
        for grupo, pendencias in pendencias_manuais.items():
            if isinstance(pendencias, list):
                for pendencia in pendencias:
                    if pendencia and pendencia.strip():
                        return "DESFAVORÁVEL"
            elif pendencias and pendencias.strip():
                return "DESFAVORÁVEL"
    
    return "FAVORÁVEL"


def montar_inconformidades_por_grupo(respostas, observacoes, pendencias_manuais=None):
    grupos = {}

    for p in perguntas:
        pid = p["id"]
        resp = respostas.get(pid)
        if not resposta_preenchida(resp):
            continue

        conformes = p.get("conformes", ["Sim", "Não se enquadra"])
        if resp not in conformes and resp in p.get("regras", {}):
            grupo = p["grupo"]
            texto = p["regras"][resp]["texto"]
            obs = observacoes.get(pid, "").strip()
            if obs:
                texto += f"\nObservação: {obs}"
            grupos.setdefault(grupo, []).append(texto)
    
    if pendencias_manuais:
        for grupo, pendencias in pendencias_manuais.items():
            if isinstance(pendencias, list):
                for pendencia in pendencias:
                    if pendencia and pendencia.strip():
                        grupos.setdefault(grupo, []).append(pendencia)
            elif pendencias and pendencias.strip():
                grupos.setdefault(grupo, []).append(pendencias)

    return grupos


def montar_inconformidades_rt(respostas, observacoes, pendencias_manuais=None):
    grupos = montar_inconformidades_por_grupo(respostas, observacoes, pendencias_manuais)

    rt = RichText()
    contador = 1

    if grupos:
        for grupo, itens in grupos.items():
            rt.add(grupo.upper(), bold=True)
            rt.add("\n\n")
            for item in itens:
                rt.add(f"{contador}. {item}")
                rt.add("\n\n")
                contador += 1
    else:
        rt.add("Não foram identificadas inconformidades.")

    return rt


def gerar_docx(dados, respostas, observacoes, conclusao, analista, matricula, setor, n_analise, pendencias_manuais=None):
    if not os.path.exists("modelo_parecer.docx"):
        st.error("Arquivo modelo_parecer.docx não encontrado.")
        st.stop()

    doc = DocxTemplate("modelo_parecer.docx")
    inconformidades_rt = montar_inconformidades_rt(respostas, observacoes, pendencias_manuais)

    matriculas_str = dados.get("matriculas", "")
    if isinstance(matriculas_str, list):
        matriculas_str = ", ".join(matriculas_str)

    context = {
        "protocolo": dados["protocolo"],
        "tipo": dados["tipo"],
        "interessado": dados["interessado"],
        "n_lotes": dados["n_lotes"],
        "matriculas": matriculas_str,
        "inconformidades": inconformidades_rt,
        "conclusao": conclusao,
        "data": f"Data: {datetime.now().strftime('%d/%m/%Y')}",
        "analista": f"Analista: {analista}",
        "matricula": matricula,
        "setor": setor,
        "n_analise": n_analise
    }

    doc.render(context)
    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer


def resumo_status_pergunta(p, resposta):
    if not resposta_preenchida(resposta):
        return "pendente"

    conformes = p.get("conformes", ["Sim", "Não se enquadra"])

    if resposta == "Não se enquadra":
        return "na"
    if resposta in conformes:
        return "conforme"
    if resposta in p.get("regras", {}):
        return "inconforme"
    return "neutro"


def progresso_percentual(respostas):
    total = len(perguntas)
    preenchidas = sum(1 for v in respostas.values() if resposta_preenchida(v))
    if total == 0:
        return 0, 0, 0.0
    pct = preenchidas / total
    return preenchidas, total, pct


def cor_progresso(pct):
    r = int(255 * (1 - pct))
    g = int(180 * pct + 60)
    b = 60
    return f"rgb({r},{g},{b})"


def render_progresso(preenchidas, total, pct, destino):
    cor = cor_progresso(pct)
    html = f"""
    <div><b>{preenchidas}/{total}</b> respostas preenchidas ({int(pct*100)}%)</div>
    <div class="progress-wrap">
        <div class="progress-bar" style="width:{pct*100:.1f}%; background:{cor};"></div>
    </div>
    """
    destino.markdown(html, unsafe_allow_html=True)


def inicializar_estados():
    if "dados_antigos" not in st.session_state:
        st.session_state["dados_antigos"] = None
    if "etapa" not in st.session_state:
        st.session_state["etapa"] = "1. Protocolo"
    if "protocolo" not in st.session_state:
        st.session_state["protocolo"] = ""
    if "tipo" not in st.session_state:
        st.session_state["tipo"] = "Loteamento"
    if "interessado" not in st.session_state:
        st.session_state["interessado"] = ""
    if "n_lotes" not in st.session_state:
        st.session_state["n_lotes"] = 1
    if "matriculas" not in st.session_state:
        st.session_state["matriculas"] = ""
    if "analista" not in st.session_state:
        st.session_state["analista"] = ""
    if "matricula_analista" not in st.session_state:
        st.session_state["matricula_analista"] = ""
    if "setor" not in st.session_state:
        st.session_state["setor"] = ""
    if "n_analise" not in st.session_state:
        st.session_state["n_analise"] = ""
    if "pendencias_manuais" not in st.session_state:
        st.session_state["pendencias_manuais"] = {}


inicializar_estados()

# -------------------------
# CABEÇALHO
# -------------------------
st.title("📐 Proanalisis v1.3")
st.caption("Análise urbanística padronizada com geração de parecer técnico")

etapas = ["1. Protocolo", "2. Analista", "3. Análise", "4. Revisão", "5. Gerar parecer"]

etapa_atual = st.sidebar.radio("📋 Etapas", etapas, index=etapas.index(st.session_state["etapa"]))
if etapa_atual != st.session_state["etapa"]:
    st.session_state["etapa"] = etapa_atual
    st.rerun()

# -------------------------
# ETAPA 1 - PROTOCOLO
# -------------------------
if st.session_state["etapa"] == "1. Protocolo":
    st.header("📋 Dados do protocolo")

    protocolo = st.text_input("N° Protocolo", value=st.session_state["protocolo"], key="protocolo_input")
    if protocolo != st.session_state["protocolo"]:
        st.session_state["protocolo"] = protocolo

    st.subheader("🏢 Dados do empreendimento")
    
    tipo = st.selectbox("Tipo do Empreendimento", ["Loteamento", "Condomínio fechado de lotes"], 
                        index=0 if st.session_state["tipo"] == "Loteamento" else 1, key="tipo_select")
    st.session_state["tipo"] = tipo
    
    interessado = st.text_input("Requerente", value=st.session_state["interessado"], key="interessado_input")
    st.session_state["interessado"] = interessado
    
    n_lotes = st.number_input("Número de Lotes", min_value=1, value=st.session_state["n_lotes"], key="n_lotes_input")
    st.session_state["n_lotes"] = n_lotes
    
    matriculas = st.text_area("Matrícula(s) do Empreendimento", value=st.session_state["matriculas"], 
                               key="matriculas_input", placeholder="Digite a(s) matrícula(s) separadas por vírgula")
    st.session_state["matriculas"] = matriculas

    st.markdown("---")
    
    if st.session_state["protocolo"]:
        ultima = carregar_ultima_analise(st.session_state["protocolo"])
        if ultima:
            st.info(f"📋 Última análise encontrada: AN{ultima['n_analise']}")
            if st.button("▶️ Continuar análise", use_container_width=True):
                st.session_state["dados_antigos"] = ultima
                st.session_state["tipo"] = ultima["dados"].get("tipo", "Loteamento")
                st.session_state["interessado"] = ultima["dados"].get("interessado", "")
                st.session_state["n_lotes"] = int(ultima["dados"].get("n_lotes", 1))
                st.session_state["matriculas"] = ultima["dados"].get("matriculas", "")
                st.session_state["etapa"] = "2. Analista"
                st.rerun()
            if st.button("➕ Iniciar nova análise", use_container_width=True):
                st.session_state["dados_antigos"] = None
                st.session_state["etapa"] = "2. Analista"
                st.rerun()
        else:
            st.success("✅ Nenhum histórico encontrado para este protocolo.")
            if st.button("Prosseguir →", use_container_width=True, type="primary"):
                st.session_state["etapa"] = "2. Analista"
                st.rerun()
    else:
        st.warning("⚠️ Informe o número do protocolo para continuar.")

# -------------------------
# ETAPA 2 - ANALISTA
# -------------------------
elif st.session_state["etapa"] == "2. Analista":
    st.header("👤 Dados do analista")
    
    st.info(f"📌 Protocolo: **{st.session_state['protocolo']}**")

    analista = st.text_input("Nome do Analista", value=st.session_state["analista"], key="analista_input")
    st.session_state["analista"] = analista
    
    matricula_analista = st.text_input("Matrícula do Analista", value=st.session_state["matricula_analista"], key="matricula_analista_input")
    st.session_state["matricula_analista"] = matricula_analista
    
    setor = st.text_input("Setor", value=st.session_state["setor"], key="setor_input")
    st.session_state["setor"] = setor
    
    n_analise_sugerida = sugerir_proxima_analise(st.session_state["protocolo"]) if st.session_state["protocolo"] else "1"
    if not st.session_state["n_analise"]:
        st.session_state["n_analise"] = n_analise_sugerida
    
    n_analise = st.text_input("Nº da Análise", value=st.session_state["n_analise"], key="n_analise_input")
    st.session_state["n_analise"] = n_analise

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Voltar", use_container_width=True):
            st.session_state["etapa"] = "1. Protocolo"
            st.rerun()
    with col2:
        if st.button("Prosseguir →", use_container_width=True, type="primary"):
            if st.session_state["analista"] and st.session_state["n_analise"]:
                st.session_state["etapa"] = "3. Análise"
                st.rerun()
            else:
                st.error("⚠️ Preencha todos os campos")

# -------------------------
# ETAPA 3 - ANÁLISE
# -------------------------
elif st.session_state["etapa"] == "3. Análise":
    st.header("🔍 Análise técnica")
    st.info(f"📌 Protocolo: **{st.session_state['protocolo']}** | Analista: **{st.session_state['analista']}**")

    respostas = {}
    observacoes = {}
    pendencias_manuais = st.session_state.get("pendencias_manuais", {})
    inconformes_sidebar = []

    for grupo in sorted(set(p["grupo"] for p in perguntas)):
        with st.expander(f"📁 {grupo}", expanded=False):
            for p in [p for p in perguntas if p["grupo"] == grupo]:
                pid = p["id"]
                chave_resp = f"resp_{pid}"
                chave_obs = f"obs_{pid}"

                if chave_resp not in st.session_state:
                    valor_padrao = st.session_state["dados_antigos"]["respostas"].get(pid) if st.session_state["dados_antigos"] else "Selecione..."
                    st.session_state[chave_resp] = valor_padrao if valor_padrao in p["opcoes"] else "Selecione..."
                if chave_obs not in st.session_state:
                    st.session_state[chave_obs] = st.session_state["dados_antigos"]["observacoes"].get(pid, "") if st.session_state["dados_antigos"] else ""

                opcoes = ["Selecione..."] + p["opcoes"]
                
                col1, col2 = st.columns([3, 1])
                with col1:
                    resposta = st.selectbox(p["pergunta"], opcoes, key=chave_resp)
                    respostas[pid] = resposta
                with col2:
                    status = resumo_status_pergunta(p, resposta)
                    if status == "inconforme":
                        st.markdown("⛔ **INCONFORME**")
                        inconformes_sidebar.append(p["pergunta"])
                    elif status == "conforme":
                        st.markdown("✅ **CONFORME**")
                    elif status == "na":
                        st.markdown("ℹ️ **NÃO SE ENQUADRA**")
                    else:
                        st.markdown("⏳ **PENDENTE**")
                
                obs = st.text_area("Observação", key=chave_obs, height=68)
                observacoes[pid] = obs
                st.markdown("---")
            
            # Inconformidades diversas
            st.markdown("### 📝 Inconformidades Diversas")
            if grupo not in pendencias_manuais:
                pendencias_manuais[grupo] = []
            
            for i, pendencia in enumerate(pendencias_manuais[grupo]):
                if pendencia:
                    col_p, col_b = st.columns([10, 1])
                    with col_p:
                        st.markdown(f"📌 {pendencia}")
                    with col_b:
                        if st.button("🗑️", key=f"del_{grupo}_{i}"):
                            pendencias_manuais[grupo].pop(i)
                            st.rerun()
            
            if st.button(f"+ Adicionar", key=f"add_{grupo}"):
                pendencias_manuais[grupo].append("")
                st.rerun()
            
            if pendencias_manuais[grupo] and not pendencias_manuais[grupo][-1]:
                nova = st.text_area("Nova inconformidade", key=f"new_{grupo}", height=68)
                if nova:
                    pendencias_manuais[grupo][-1] = nova
                    st.rerun()

    st.session_state["pendencias_manuais"] = pendencias_manuais
    preenchidas, total, pct = progresso_percentual(respostas)
    render_progresso(preenchidas, total, pct, st)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Voltar", use_container_width=True):
            st.session_state["etapa"] = "2. Analista"
            st.rerun()
    with col2:
        if st.button("Prosseguir →", use_container_width=True, type="primary"):
            st.session_state["respostas_temp"] = respostas
            st.session_state["observacoes_temp"] = observacoes
            st.session_state["etapa"] = "4. Revisão"
            st.rerun()

# -------------------------
# ETAPA 4 - REVISÃO
# -------------------------
elif st.session_state["etapa"] == "4. Revisão":
    st.header("📋 Revisão da análise")
    
    respostas = st.session_state.get("respostas_temp", {})
    observacoes = st.session_state.get("observacoes_temp", {})
    pendencias_manuais = st.session_state.get("pendencias_manuais", {})
    
    preenchidas, total, pct = progresso_percentual(respostas)
    render_progresso(preenchidas, total, pct, st)
    
    conclusao = definir_conclusao(respostas, pendencias_manuais)
    
    st.subheader("📌 Resumo")
    st.write(f"**Protocolo:** {st.session_state['protocolo']}")
    st.write(f"**Requerente:** {st.session_state['interessado']}")
    
    if conclusao == "FAVORÁVEL":
        st.success(f"✅ Conclusão: {conclusao}")
    else:
        st.error(f"❌ Conclusão: {conclusao}")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Voltar", use_container_width=True):
            st.session_state["etapa"] = "3. Análise"
            st.rerun()
    with col2:
        if st.button("Gerar Parecer →", use_container_width=True, type="primary"):
            st.session_state["etapa"] = "5. Gerar parecer"
            st.rerun()

# -------------------------
# ETAPA 5 - GERAR PARECER
# -------------------------
elif st.session_state["etapa"] == "5. Gerar parecer":
    st.header("📄 Geração do parecer")
    
    respostas = st.session_state.get("respostas_temp", {})
    observacoes = st.session_state.get("observacoes_temp", {})
    pendencias_manuais = st.session_state.get("pendencias_manuais", {})
    
    dados = {
        "protocolo": st.session_state.get("protocolo", ""),
        "tipo": st.session_state.get("tipo", ""),
        "interessado": st.session_state.get("interessado", ""),
        "n_lotes": st.session_state.get("n_lotes", 1),
        "matriculas": st.session_state.get("matriculas", "")
    }
    
    conclusao = definir_conclusao(respostas, pendencias_manuais)
    
    st.write(f"**Protocolo:** {dados['protocolo']}")
    st.write(f"**Conclusão:** {conclusao}")
    
    if st.button("📄 Gerar Parecer Técnico", use_container_width=True, type="primary"):
        if not dados["protocolo"]:
            st.error("Protocolo não informado")
        elif not st.session_state.get("analista"):
            st.error("Analista não informado")
        elif not os.path.exists("modelo_parecer.docx"):
            st.error("Arquivo modelo_parecer.docx não encontrado")
        else:
            try:
                arquivo = gerar_docx(
                    dados=dados, respostas=respostas, observacoes=observacoes,
                    conclusao=conclusao, analista=st.session_state["analista"],
                    matricula=st.session_state["matricula_analista"], setor=st.session_state["setor"],
                    n_analise=st.session_state["n_analise"], pendencias_manuais=pendencias_manuais
                )
                
                salvar_historico(dados, respostas, observacoes, conclusao, st.session_state["analista"],
                                st.session_state["n_analise"], arquivo, pendencias_manuais)
                
                nome = f"PU_{dados['protocolo'].replace('/', '-')}_AN{st.session_state['n_analise']}.docx"
                st.success("✅ Parecer gerado!")
                st.download_button("⬇️ Baixar", data=arquivo, file_name=nome, use_container_width=True)
            except Exception as e:
                st.error(f"Erro: {e}")

    if st.button("← Voltar", use_container_width=True):
        st.session_state["etapa"] = "4. Revisão"
        st.rerun()
