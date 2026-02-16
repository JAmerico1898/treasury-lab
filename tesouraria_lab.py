"""
Laboratório de Operações de Tesouraria — Hub Central
MBA em Bancos e Instituições Financeiras — FGV
"""

import streamlit as st

# Configuração da página (deve ser a primeira chamada Streamlit)
st.set_page_config(
    page_title="Laboratório de Tesouraria",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Importação dos módulos
import module_01_operacoes_tesouraria
import module_02_ettj_brasil
import module_03_pricing
import module_04_carrying

# ============================================================================
#  MÓDULO 5 — SUGESTÕES (embutido, sem arquivo externo)
# ============================================================================
def render_sugestoes():
    """Caixa de sugestões e dúvidas — Pushover notification."""
    import requests
    from datetime import datetime

    st.markdown("## 💬 Sugestões, Dúvidas e Feedback")
    st.markdown(
        '<div class="info-box">'
        "Use este canal para enviar sugestões de melhoria, relatar problemas, "
        "tirar dúvidas ou deixar comentários sobre o conteúdo e o aplicativo."
        '</div>', unsafe_allow_html=True)

    st.markdown("---")

    with st.form("form_sugestao", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            nome = st.text_input("Seu nome (opcional)", placeholder="Ex.: Maria Silva")
            tipo = st.selectbox("Tipo de mensagem",
                                ["💡 Sugestão de melhoria",
                                 "❓ Dúvida sobre o conteúdo",
                                 "🐛 Relato de problema / bug",
                                 "📝 Comentário geral",
                                 "⭐ Elogio"])
        with col2:
            email = st.text_input("Seu e-mail (opcional)", placeholder="Ex.: maria@email.com")
            modulo_ref = st.selectbox("Módulo relacionado",
                                     ["Geral / Todos",
                                      "Módulo 1 — Operações Fundamentais",
                                      "Módulo 2 — ETTJ",
                                      "Módulo 3 — Precificação",
                                      "Módulo 4 — Gestão de Carregamento",
                                      "Hub central / Navegação"])
            urgencia = st.selectbox("Prioridade",
                                   ["🟢 Baixa — quando puder",
                                    "🟡 Média — próxima atualização",
                                    "🔴 Alta — impede o uso"])
        mensagem = st.text_area("Sua mensagem", height=150,
                                placeholder="Descreva sua sugestão, dúvida ou problema...")
        enviado = st.form_submit_button("📤 Enviar mensagem", use_container_width=True)

    if enviado:
        if not mensagem.strip():
            st.warning("Por favor, escreva uma mensagem antes de enviar.")
        else:
            # Pushover
            PUSHOVER_API_TOKEN = st.secrets.get("PUSHOVER_API_TOKEN", "")
            PUSHOVER_USER_KEY = st.secrets.get("PUSHOVER_USER_KEY", "")

            titulo_push = f"[Tesouraria] {tipo.split(' ', 1)[1]} — {modulo_ref}"
            corpo_push = (
                f"📨 {tipo}\n"
                f"📚 {modulo_ref}\n"
                f"🚦 {urgencia}\n"
                f"👤 {nome or 'Anônimo'}\n"
                f"📧 {email or 'Não informado'}\n"
                f"🕐 {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n"
                f"{mensagem}"
            )

            sucesso = False
            if PUSHOVER_API_TOKEN and PUSHOVER_USER_KEY:
                try:
                    resp = requests.post("https://api.pushover.net/1/messages.json", data={
                        "token": PUSHOVER_API_TOKEN,
                        "user": PUSHOVER_USER_KEY,
                        "title": titulo_push,
                        "message": corpo_push,
                        "priority": 0,
                    }, timeout=10)
                    sucesso = resp.status_code == 200
                except Exception:
                    sucesso = False

            if sucesso:
                st.success("✅ Mensagem enviada com sucesso! O professor receberá uma notificação.")
            else:
                st.info("📝 Mensagem registrada. (Notificação push não configurada — "
                        "configure PUSHOVER_API_TOKEN e PUSHOVER_USER_KEY em st.secrets.)")

            with st.expander("📋 Cópia da mensagem enviada"):
                st.code(corpo_push, language=None)

    # FAQ rápido
    st.markdown("---")
    st.markdown("### ❓ Perguntas Frequentes")
    faqs = [
        ("O app travou / não carrega", "Tente recarregar a página (F5). Se persistir, "
         "limpe o cache do navegador ou troque de navegador."),
        ("Os gráficos não aparecem", "Verifique se o plotly está instalado: pip install plotly. "
         "Em alguns ambientes corporativos, o firewall pode bloquear CDNs."),
        ("Quero usar dados reais", "Cada módulo aceita CSVs na pasta data/. Consulte os "
         "comentários no código-fonte para ver o formato esperado."),
        ("Posso usar o app no celular?", "Sim, o Streamlit é responsivo. Para melhor experiência, "
         "use em modo paisagem ou em tablet."),
    ]
    for pergunta, resposta in faqs:
        with st.expander(f"**{pergunta}**"):
            st.markdown(resposta)


# ============================================================================
#  SESSION STATE
# ============================================================================
if 'selected_option' not in st.session_state:
    st.session_state.selected_option = None

def select_option(option):
    st.session_state.selected_option = option

def voltar_ao_hub():
    st.session_state.selected_option = None

# ============================================================================
#  CONFIGURAÇÃO DE MÓDULOS
# ============================================================================
options_config = [
    {"key": "M1", "label": "Módulo 1. 🏦 Operações Fundamentais\nCaptação, Aplicação e Gestão de Caixa"},
    {"key": "M2", "label": "Módulo 2. 📈 Curva de Juros (ETTJ)\nConstrução, Interpolação e Cenários"},
    {"key": "M3", "label": "Módulo 3. 💰 Precificação de Ativos\nTítulos Públicos, Bancários e Corporativos"},
    {"key": "M4", "label": "Módulo 4. 🎯 Gestão de Carregamento\nEstratégias, Duration e Imunização"},
    {"key": "M5", "label": "💬 Sugestões e Dúvidas\nFale com o Professor"},
]

KEY_TO_FULL = {
    "M1": "M1 — Operações Fundamentais de Tesouraria",
    "M2": "M2 — Estrutura a Termo da Taxa de Juros",
    "M3": "M3 — Precificação de Ativos de Renda Fixa",
    "M4": "M4 — Gestão de Carregamento de Ativos",
    "M5": "Sugestões, Dúvidas e Feedback",
}

module_map = {
    "M1": module_01_operacoes_tesouraria.render,
    "M2": module_02_ettj_brasil.render,
    "M3": module_03_pricing.render,
    "M4": module_04_carrying.render,
    "M5": render_sugestoes,
}

# ============================================================================
#  CSS — ESTILIZAÇÃO
# ============================================================================
HUB_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,500;9..40,700&family=Playfair+Display:wght@600;700&display=swap');

/* ── Hub header ── */
.hub-title {
    font-family: 'Playfair Display', Georgia, serif;
    font-weight: 700;
    font-size: 2.4rem;
    text-align: center;
    color: #1B3A5C;
    margin: 0.3rem 0 0.1rem 0;
    letter-spacing: -0.5px;
}
.hub-subtitle {
    font-family: 'DM Sans', sans-serif;
    font-weight: 300;
    font-size: 1.05rem;
    text-align: center;
    color: #6b7280;
    margin-bottom: 1rem;
    letter-spacing: 0.3px;
}
.hub-divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #2E75B6, transparent);
    margin: 0.5rem 0 1.2rem 0;
}

/* ── Column gap ── */
div[data-testid="stHorizontalBlock"] {
    gap: 0.7rem !important;
}

/* ── Constrain hub width ── */
section[data-testid="stMain"] > div {
    max-width: 900px;
    margin: 0 auto;
}

/* ── Info box (reused inside modules) ── */
.info-box {
    background: #EAF3F8;
    border-left: 4px solid #2E75B6;
    padding: 1rem 1.2rem;
    border-radius: 0 8px 8px 0;
    margin: 0.8rem 0;
    font-size: 0.95rem;
    line-height: 1.5;
}

/* ═══════════════════════════════════════════════════════
   ESTILIZAÇÃO DOS st.button NATIVOS COMO CARDS
   Cores da paleta de tesouraria por linha
   ═══════════════════════════════════════════════════════ */

.row-1 .stButton > button { --accent: #2E75B6; }   /* azul — módulos 1-2 */
.row-2 .stButton > button { --accent: #0E7C7B; }   /* teal — módulos 3-4 */
.row-3 .stButton > button { --accent: #C55A11; }   /* accent — sugestões */

/* Botão base → visual de card */
.row-1 .stButton > button,
.row-2 .stButton > button,
.row-3 .stButton > button {
    background: linear-gradient(145deg, #ffffff 0%, #f8f9fc 100%) !important;
    border: 1px solid #e2e6ed !important;
    border-top: 3.5px solid var(--accent) !important;
    border-radius: 14px !important;
    padding: 1.2rem 1.1rem !important;
    min-height: 80px !important;
    max-height: 120px !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: all 0.28s cubic-bezier(.4,0,.2,1) !important;
    
    /* Texto */
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    color: #1e293b !important;
    line-height: 1.55 !important;
    text-align: center !important;
    white-space: pre-line !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

/* Hover → eleva como card */
.row-1 .stButton > button:hover,
.row-2 .stButton > button:hover,
.row-3 .stButton > button:hover {
    transform: translateY(-4px) !important;
    box-shadow: 0 10px 30px rgba(0,0,0,0.07), 0 2px 8px rgba(0,0,0,0.04) !important;
    border-color: #cbd5e1 !important;
    border-top-color: var(--accent) !important;
    background: linear-gradient(145deg, #ffffff 0%, #EAF3F8 100%) !important;
}

/* Focus */
.row-1 .stButton > button:focus,
.row-2 .stButton > button:focus,
.row-3 .stButton > button:focus {
    box-shadow: 0 0 0 2px var(--accent) !important;
}

/* Active */
.row-1 .stButton > button:active,
.row-2 .stButton > button:active,
.row-3 .stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Welcome ── */
.welcome-box {
    text-align: center;
    padding: 2rem 1rem 1.5rem 1rem;
    font-family: 'DM Sans', sans-serif;
}
.welcome-box h3 {
    font-weight: 500;
    color: #1B3A5C;
    font-size: 1.1rem;
    margin-bottom: 0.2rem;
}
.welcome-box p {
    font-size: 0.88rem;
    color: #a0aec0;
}

/* ── Footer ── */
.hub-footer {
    text-align: center;
    color: #94a3b8;
    font-size: 0.82rem;
    font-family: 'DM Sans', sans-serif;
    padding: 0.5rem 0 1rem 0;
}
</style>
"""

# ============================================================================
#  SE UM MÓDULO ESTÁ SELECIONADO → RENDERIZA SÓ O MÓDULO
# ============================================================================
if st.session_state.selected_option is not None:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;500;700&display=swap');
    .info-box{background:#EAF3F8;border-left:4px solid #2E75B6;padding:1rem 1.2rem;
      border-radius:0 8px 8px 0;margin:.8rem 0;font-size:.95rem;line-height:1.5}
    </style>
    """, unsafe_allow_html=True)

    st.button("⬅️ Voltar ao Menu Principal", on_click=voltar_ao_hub)
    st.markdown("<hr style='border:0; height:1px; background:linear-gradient(90deg, transparent, #2E75B6, transparent);'>",
                unsafe_allow_html=True)

    render_func = module_map.get(st.session_state.selected_option)
    if render_func:
        render_func()

    st.divider()
    st.markdown("""
    <div style="text-align:center; color:#94a3b8; font-size:0.82rem; font-family:'DM Sans',sans-serif; padding:0.5rem 0 1rem 0;">
        🏛️ © 2026 Laboratório de Operações de Tesouraria | Desenvolvido para fins educacionais<br>
        Prof. José Américo — FGV
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
#  SENÃO → MOSTRA O HUB
# ============================================================================
else:
    st.markdown(HUB_CSS, unsafe_allow_html=True)

    # Header
    st.markdown('<div class="hub-title">Laboratório de Operações de Tesouraria</div>', unsafe_allow_html=True)
    st.markdown('<div class="hub-subtitle">MBA em Bancos e Instituições Financeiras</div>', unsafe_allow_html=True)
    st.markdown('<hr class="hub-divider">', unsafe_allow_html=True)

    # Grid: Row 1 (M1, M2), Row 2 (M3, M4), Row 3 (Sugestões centralizado)
    # Row 1: M1, M2
    st.markdown('<div class="row-1">', unsafe_allow_html=True)
    cols = st.columns(2, gap="medium")
    for j, col in enumerate(cols):
        cfg = options_config[j]
        with col:
            st.button(
                cfg["label"],
                key=f"btn_{j}",
                use_container_width=True,
                on_click=select_option,
                args=(cfg["key"],)
            )
    st.markdown('</div>', unsafe_allow_html=True)

    # Row 2: M3, M4
    st.markdown('<div class="row-2">', unsafe_allow_html=True)
    cols2 = st.columns(2, gap="medium")
    for j in range(2):
        cfg = options_config[2 + j]
        with cols2[j]:
            st.button(
                cfg["label"],
                key=f"btn_{2 + j}",
                use_container_width=True,
                on_click=select_option,
                args=(cfg["key"],)
            )
    st.markdown('</div>', unsafe_allow_html=True)

    # Row 3: Sugestões (centralizado)
    st.markdown('<div class="row-3">', unsafe_allow_html=True)
    _, col_center, _ = st.columns([1, 1, 1])
    with col_center:
        cfg = options_config[4]
        st.button(
            cfg["label"],
            key="btn_4",
            use_container_width=True,
            on_click=select_option,
            args=(cfg["key"],)
        )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<hr class="hub-divider">', unsafe_allow_html=True)

    st.markdown("""
    <div class="welcome-box">
        <h3>👆 Selecione um módulo para começar</h3>
        <p>Cada módulo contém simuladores interativos, visualizações e exercícios guiados.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hub-footer">
        🏛️ © 2026 Laboratório de Operações de Tesouraria | Desenvolvido para fins educacionais<br>
        Prof. José Américo — FGV
    </div>
    """, unsafe_allow_html=True)