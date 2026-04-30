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
# Injetar JavaScript para garantir o estilo do dropdown
st.markdown("""
<script>
// Aguarda o DOM carregar completamente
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
    /* Fundo principal da aplicação */
    .stApp {
        background: linear-gradient(135deg, #e8f0fe 0%, #d4e4fc 100%);
    }
    
    /* Fundo dos containers principais */
    .main > div {
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a5276 0%, #1a3a5c 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] select {
        background-color: #2c5a7a !important;
        color: white !important;
    }
    
    /* Campos de input */
    .stTextInput input, .stTextArea textarea, .stNumberInput input {
        background-color: white !important;
        color: #1a1a1a !important;
        border: 1px solid #c5d5e6 !important;
        border-radius: 6px !important;
    }
    
    /* Select box */
    .stSelectbox select {
        background-color: white !important;
        color: #1a1a1a !important;
        border: 1px solid #c5d5e6 !important;
        border-radius: 6px !important;
    }
    
    /* Labels */
    .stTextInput label, .stSelectbox label, .stTextArea label, .stNumberInput label {
        color: #1a5276 !important;
        font-weight: 600 !important;
    }
    
    /* Botões */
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
    
    /* Progresso */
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
    
    /* Cards */
    .card {
        padding: 0.8rem 1rem;
        border: 1px solid #c5d5e6;
        border-radius: 10px;
        background: #f8fafd;
        margin-bottom: 0.6rem;
    }
    
    /* Status badges */
    .status-badge {
        padding: 8px 12px;
        border-radius: 6px;
        margin-top: 28px;
        text-align: center;
    }
    
    /* DROPDOWN CSS - Fundo escuro, texto branco */
    div[data-baseweb="menu"] {
        background-color: #1a1a2e !important;
        border: 1px solid #2c6b96 !important;
        border-radius: 8px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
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
    
    /* Scrollbar */
    div[data-baseweb="menu"]::-webkit-scrollbar {
        width: 8px;
    }
    
    div[data-baseweb="menu"]::-webkit-scrollbar-track {
        background: #2a2a3e;
        border-radius: 4px;
    }
    
    div[data-baseweb="menu"]::-webkit-scrollbar-thumb {
        background: #2c6b96;
        border-radius: 4px;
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
def carregar_perguntas_txt(caminho):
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

# -------------------------
# INICIALIZAÇÃO
# -------------------------
inicializar_estados()

# -------------------------
# CABEÇALHO
# -------------------------
st.title("📐 Proanalisis v1.3")
st.caption("Análise urbanística padronizada com geração de parecer técnico")

etapas = [
    "1. Protocolo",
    "2. Analista",
    "3. Análise",
    "4. Revisão",
    "5. Gerar parecer"
]

etapa_atual = st.sidebar.radio("📋 Etapas", etapas, index=etapas.index(st.session_state["etapa"]))
if etapa_atual != st.session_state["etapa"]:
    st.session_state["etapa"] = etapa_atual
    st.rerun()

# [CONTINUA COM O RESTO DO SEU CÓDIGO - ETAPAS 1, 2, 3, 4, 5]
# ... mantenha o restante do seu código existente ...