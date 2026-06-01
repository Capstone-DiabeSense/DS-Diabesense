import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Diabetes Risk Analysis Dashboard",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# DARK MODE STATE
# ==================================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

is_dark = st.session_state.dark_mode

# ==================================================
# CUSTOM CSS — CLEAN HEALTHCARE THEME + DARK MODE
# ==================================================


st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* ── Light theme (default) ── */
    :root {{
        --primary:       #00BFA6;
        --primary-dark:  #00897B;
        --primary-light: {'#0D3331' if is_dark else '#E0F7F3'};
        --primary-glow:  rgba(0,191,166,0.12);
        --accent-red:    #EF5350;
        --accent-amber:  #FFA726;
        --accent-blue:   #42A5F5;
        --accent-purple: #AB47BC;
        --bg-page:       {'#0B1120' if is_dark else '#F5F7FA'};
        --bg-card:       {'#111827' if is_dark else '#FFFFFF'};
        --text-primary:  {'#E2E8F0' if is_dark else '#0F1B2D'};
        --text-secondary:{'#94A3B8' if is_dark else '#5E6E82'};
        --text-tertiary: {'#64748B' if is_dark else '#94A3B8'};
        --border:        {'#1E293B' if is_dark else '#E8ECF1'};
        --shadow-sm:     {'0 1px 3px rgba(0,0,0,0.3)' if is_dark else '0 1px 3px rgba(0,0,0,0.04)'};
        --shadow-md:     {'0 4px 16px rgba(0,0,0,0.4)' if is_dark else '0 4px 16px rgba(0,0,0,0.06)'};
        --shadow-lg:     {'0 8px 30px rgba(0,0,0,0.5)' if is_dark else '0 8px 30px rgba(0,0,0,0.08)'};
        --radius-sm:     8px;
        --radius-md:     12px;
        --radius-lg:     16px;
        --insight-bg:    {'linear-gradient(135deg, #0D2818 0%, #111827 100%)' if is_dark else 'linear-gradient(135deg, #DFFCE8 0%, #EDFFF2 60%, #FFFFFF 100%)'};
        --insight-border: {'rgba(0,191,166,0.15)' if is_dark else 'rgba(0,230,118,0.2)'};
        --insight-left:  {'#00BFA6' if is_dark else '#00E676'};
        --insight-tag-bg: {'rgba(0,191,166,0.15)' if is_dark else '#DFFCE8'};
        --insight-tag-color: {'#4ADE80' if is_dark else '#0D9E3F'};
        --grid-color:    {'rgba(30,41,59,0.8)' if is_dark else 'rgba(232,236,241,0.7)'};
        --grid-line:     {'#1E293B' if is_dark else '#E8ECF1'};
        --header-gradient: {'linear-gradient(135deg, #00897B 0%, #004D40 50%, #002620 100%)' if is_dark else 'linear-gradient(135deg, #00BFA6 0%, #00897B 50%, #004D40 100%)'};
        --exec-gradient:   {'linear-gradient(135deg, #00897B 0%, #004D40 50%, #002620 100%)' if is_dark else 'linear-gradient(135deg, #00BFA6 0%, #00897B 50%, #004D40 100%)'};
        --kpi-tosca-grad: {'linear-gradient(135deg, #2DD4BF, #00BFA6)' if is_dark else 'linear-gradient(135deg, #00BFA6, #00897B)'};
        --kpi-mint-grad:  {'linear-gradient(135deg, #4ADE80, #22C55E)' if is_dark else 'linear-gradient(135deg, #22C55E, #16A34A)'};
    }}

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }}

    /* Apply bg to Streamlit main area */
    .stApp {{
        background-color: var(--bg-page) !important;
        color: var(--text-primary) !important;
    }}
    .stApp p, .stApp span, .stApp li, .stApp h1, .stApp h2, .stApp h3 {{
        color: var(--text-primary);
    }}

    .main .block-container {{
        padding: 1.5rem 2rem 3rem 2rem;
        max-width: 1260px;
    }}

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(160deg, #00897B 0%, #00796B 50%, #004D40 100%);
        border-right: none;
        position: relative;
        overflow: hidden;
    }}
    section[data-testid="stSidebar"]::before {{
        content: '';
        position: absolute;
        top: -60px;
        right: -40px;
        width: 200px;
        height: 200px;
        background: rgba(255,255,255,0.08);
        border-radius: 50%;
        pointer-events: none;
    }}
    section[data-testid="stSidebar"]::after {{
        content: '';
        position: absolute;
        bottom: 60px;
        left: -50px;
        width: 160px;
        height: 160px;
        background: rgba(255,255,255,0.06);
        border-radius: 50%;
        pointer-events: none;
    }}

    section[data-testid="stSidebar"] .stRadio > div {{
        gap: 0;
    }}

    /* Hide radio button circles */
    section[data-testid="stSidebar"] .stRadio > div > label > div:first-child {{
        display: none !important;
    }}

    section[data-testid="stSidebar"] .stRadio > div > label {{
        background: transparent;
        border-radius: 0;
        padding: 14px 18px 14px 20px !important;
        margin: 0;
        transition: all 0.25s ease;
        border: none;
        border-left: 3px solid transparent;
        font-weight: 500;
        color: rgba(255,255,255,0.65) !important;
        font-size: 15.5px;
        letter-spacing: 0.1px;
        position: relative;
    }}

    section[data-testid="stSidebar"] .stRadio > div > label:hover {{
        background: rgba(255,255,255,0.06);
        color: #FFFFFF !important;
        border-left-color: rgba(255,255,255,0.4);
        padding-left: 26px !important;
    }}

    section[data-testid="stSidebar"] .stRadio > div > label[data-checked="true"],
    section[data-testid="stSidebar"] .stRadio > div > label[aria-checked="true"] {{
        background: rgba(255,255,255,0.08) !important;
        border-left: 3px solid #FFFFFF !important;
        color: #FFFFFF !important;
        font-weight: 700;
        padding-left: 26px !important;
    }}

    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {{
        color: #FFFFFF !important;
    }}

    /* ── Page Header ── */
    .page-header {{
        background: var(--header-gradient);
        border-radius: var(--radius-lg);
        padding: 36px 40px;
        margin-bottom: 32px;
        position: relative;
        overflow: hidden;
        {'border: 1px solid rgba(0,191,166,0.2);' if is_dark else ''}
    }}
    .page-header::before {{
        content: '';
        position: absolute;
        top: -40%;
        right: -10%;
        width: 300px;
        height: 300px;
        background: rgba(255,255,255,0.06);
        border-radius: 50%;
    }}
    .page-header::after {{
        content: '';
        position: absolute;
        bottom: -60%;
        right: 15%;
        width: 200px;
        height: 200px;
        background: rgba(255,255,255,0.04);
        border-radius: 50%;
    }}
    .page-header-badge {{
        display: inline-block;
        background: rgba(255,255,255,0.15);
        color: #FFFFFF;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        padding: 5px 14px;
        border-radius: 20px;
        margin-bottom: 14px;
    }}
    .page-header h1 {{
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-size: 26px;
        font-weight: 800;
        margin: 0 0 8px 0;
        position: relative;
        z-index: 1;
    }}
    .page-header p {{
        color: rgba(255,255,255,0.8) !important;
        -webkit-text-fill-color: rgba(255,255,255,0.8) !important;
        font-size: 14.5px;
        margin: 0;
        max-width: 640px;
        line-height: 1.6;
        position: relative;
        z-index: 1;
    }}
    .page-header .page-header-badge {{
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }}

    /* ── Section Title ── */
    .section-title {{
        font-size: 16px;
        font-weight: 700;
        color: var(--text-primary);
        margin: 32px 0 16px 0;
        padding-bottom: 12px;
        border-bottom: 2px solid var(--primary-light);
        letter-spacing: -0.2px;
    }}
    .section-title span {{
        color: var(--primary);
        margin-right: 2px;
    }}

    /* ── KPI Card ── */
    .kpi-card {{
        background: var(--bg-card);
        border-radius: var(--radius-md);
        padding: 26px 24px;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border);
        transition: all 0.2s ease;
        height: 100%;
        position: relative;
        overflow: hidden;
    }}
    .kpi-card:hover {{
        box-shadow: var(--shadow-md);
        transform: translateY(-2px);
    }}
    .kpi-card .kpi-value {{
        font-size: 32px;
        font-weight: 800;
        line-height: 1.1;
        letter-spacing: -0.5px;
        margin-bottom: 4px;
    }}
    .kpi-card .kpi-label {{
        font-size: 12px;
        font-weight: 500;
        color: var(--text-tertiary);
        margin-top: 6px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    /* 2-color accent system: tosca + mint */
    .kpi-card.kpi-tosca {{
        border-top: 3px solid #00BFA6;
    }}
    .kpi-card.kpi-tosca .kpi-value {{
        background: var(--kpi-tosca-grad);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}
    .kpi-card.kpi-mint {{
        border-top: 3px solid #4ADE80;
    }}
    .kpi-card.kpi-mint .kpi-value {{
        background: var(--kpi-mint-grad);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}

    /* ── Insight Card ── */
    .insight-card {{
        background: var(--insight-bg);
        border-radius: var(--radius-md);
        padding: 22px 24px;
        border: 1px solid var(--insight-border);
        box-shadow: var(--shadow-sm);
        margin: 10px 0;
        border-left: 3px solid var(--insight-left);
        transition: box-shadow 0.2s ease;
    }}
    .insight-card:hover {{
        box-shadow: var(--shadow-md);
    }}

    .insight-card .insight-tag {{
        display: inline-block;
        font-size: 10.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        padding: 3px 10px;
        border-radius: 4px;
        margin-bottom: 10px;
        background: var(--insight-tag-bg);
        color: var(--insight-tag-color);
    }}

    .insight-card .insight-heading {{
        font-size: 15px;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 8px;
        line-height: 1.3;
    }}
    .insight-card .insight-text {{
        font-size: 13.5px;
        color: var(--text-secondary);
        line-height: 1.7;
    }}

    /* ── Executive Summary ── */
    .exec-summary {{
        background: var(--exec-gradient);
        border-radius: var(--radius-md);
        padding: 28px 32px;
        color: #FFF;
        margin: 28px 0 24px 0;
        {'border: 1px solid rgba(0,191,166,0.2);' if is_dark else ''}
    }}
    .exec-summary .exec-label {{
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: rgba(255,255,255,0.6);
        margin-bottom: 10px;
    }}
    .exec-summary .exec-text {{
        font-size: 14.5px;
        line-height: 1.75;
        color: rgba(255,255,255,0.95);
    }}
    .exec-summary .exec-text b {{
        color: #C8FFF4;
    }}

    /* ── Sidebar brand ── */
    .sidebar-brand {{
        padding: 20px 0 6px 0;
        text-align: center;
        position: relative;
        z-index: 1;
    }}
    .sidebar-brand .brand-dot {{
        display: inline-block;
        width: 10px;
        height: 10px;
        background: #FFFFFF;
        border-radius: 50%;
        margin-right: 6px;
        vertical-align: middle;
    }}
    .sidebar-brand .brand-name {{
        font-size: 16px;
        font-weight: 800;
        color: #FFFFFF !important;
        letter-spacing: -0.3px;
    }}
    .sidebar-brand .brand-sub {{
        font-size: 11.5px;
        color: rgba(255,255,255,0.7) !important;
        margin-top: 2px;
    }}
    .sidebar-divider {{
        width: 32px;
        height: 3px;
        background: rgba(255,255,255,0.5);
        border-radius: 2px;
        margin: 12px auto 18px auto;
    }}

    /* ── Sidebar info box ── */
    .sidebar-info {{
        background: rgba(255,255,255,0.15);
        border-radius: var(--radius-sm);
        padding: 14px 16px;
        margin-top: 24px;
        border: 1px solid rgba(255,255,255,0.2);
        position: relative;
        z-index: 1;
    }}
    .sidebar-info .si-label {{
        font-size: 10.5px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: rgba(255,255,255,0.65) !important;
        margin-bottom: 8px;
    }}
    .sidebar-info .si-row {{
        font-size: 13px;
        color: #FFFFFF !important;
        line-height: 1.9;
    }}

    /* ── Theme toggle (top-right fixed button) ── */
    div[data-testid="stSidebar"] .stButton:has(button[kind="secondary"][data-testid="stBaseButton-secondary"]):last-of-type {{
        position: fixed !important;
        top: 14px;
        right: 20px;
        z-index: 999999;
        width: 42px;
        height: 42px;
    }}
    /* Also target by a wrapper class approach */
    .theme-btn-wrap {{
        position: fixed !important;
        top: 14px;
        right: 20px;
        z-index: 999999;
    }}
    .theme-btn-wrap .stButton {{
        width: 42px !important;
        height: 42px !important;
    }}
    .theme-btn-wrap button {{
        width: 42px !important;
        height: 42px !important;
        min-height: 0 !important;
        padding: 0 !important;
        border-radius: 50% !important;
        border: 1px solid {'rgba(255,255,255,0.15)' if is_dark else '#E8ECF1'} !important;
        background: {'rgba(17,24,39,0.85)' if is_dark else 'rgba(255,255,255,0.95)'} !important;
        box-shadow: {'0 2px 12px rgba(0,0,0,0.4)' if is_dark else '0 2px 12px rgba(0,0,0,0.08)'} !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        transition: all 0.25s ease;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        cursor: pointer;
    }}
    .theme-btn-wrap button:hover {{
        transform: scale(1.12);
        box-shadow: {'0 4px 20px rgba(0,191,166,0.3)' if is_dark else '0 4px 20px rgba(0,0,0,0.12)'} !important;
        border-color: #00BFA6 !important;
        background: {'rgba(17,24,39,0.95)' if is_dark else 'rgba(255,255,255,1)'} !important;
    }}
    .theme-btn-wrap button:active {{
        transform: scale(0.95);
    }}
    .theme-btn-wrap button p {{
        font-size: 18px !important;
        line-height: 1 !important;
        margin: 0 !important;
        padding: 0 !important;
    }}

    /* ── Footer ── */
    .dashboard-footer {{
        text-align: center;
        padding: 28px 0 8px 0;
        margin-top: 48px;
        border-top: 1px solid var(--border);
    }}
    .dashboard-footer .ft-main {{
        font-size: 13px;
        font-weight: 600;
        color: var(--text-secondary);
    }}
    .dashboard-footer .ft-sub {{
        font-size: 11.5px;
        color: var(--text-tertiary);
        margin-top: 4px;
    }}

    /* ── Streamlit overrides ── */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header[data-testid="stHeader"] {{
        background: {'rgba(11,17,32,0.8)' if is_dark else 'transparent'} !important;
        backdrop-filter: {'blur(10px)' if is_dark else 'none'};
    }}

    hr {{
        border: none;
        border-top: 1px solid var(--border);
        margin: 24px 0;
    }}

    .stDataFrame {{
        border-radius: var(--radius-md);
        overflow: hidden;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border);
    }}

    /* ── Dataframe header ── */
    .stDataFrame [data-testid="stDataFrameResizable"] th,
    .stDataFrame thead th {{
        background: linear-gradient(135deg, #00BFA6, #4ADE80) !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }}

    /* ── Chart card wrapper ── */
    .chart-card {{
        background: var(--bg-card);
        border-radius: var(--radius-md);
        padding: 20px;
        border: 1px solid var(--border);
        box-shadow: var(--shadow-sm);
        margin-bottom: 20px;
    }}
</style>
""", unsafe_allow_html=True)



# ==================================================
# PLOTLY THEME (adapts to dark mode)
# ==================================================

TEAL = "#00BFA6"
TEAL_DARK = "#00897B"
TEAL_LIGHT = "#B2DFDB"
PALETTE = ["#00BFA6", "#42A5F5", "#AB47BC", "#FFA726", "#EF5350", "#66BB6A"]

if is_dark:
    _font_color = "#E2E8F0"
    _title_color = "#E2E8F0"
    _grid_color = "rgba(30,41,59,0.8)"
    _line_color = "#1E293B"
    _axis_color = "#94A3B8"
    _legend_bg = "rgba(17,24,39,0.9)"
    _legend_border = "#1E293B"
    _hover_bg = "#1E293B"
    _hover_font = "#E2E8F0"
    _bar_text_color = "#E2E8F0"
else:
    _font_color = "#0F1B2D"
    _title_color = "#0F1B2D"
    _grid_color = "rgba(232,236,241,0.7)"
    _line_color = "#E8ECF1"
    _axis_color = "#5E6E82"
    _legend_bg = "rgba(255,255,255,0.9)"
    _legend_border = "#E8ECF1"
    _hover_bg = "#0F1B2D"
    _hover_font = "#FFFFFF"
    _bar_text_color = "#0F1B2D"

PLOTLY_LAYOUT = dict(
    font=dict(family="Plus Jakarta Sans, sans-serif", color=_font_color, size=13),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=16, r=16, t=52, b=16),
    title_font=dict(size=15, color=_title_color),
    legend=dict(
        bgcolor=_legend_bg,
        bordercolor=_legend_border,
        borderwidth=1,
        font=dict(size=12, color=_font_color),
    ),
    hoverlabel=dict(
        bgcolor=_hover_bg,
        font_size=13,
        font_family="Plus Jakarta Sans, sans-serif",
        font_color=_hover_font,
        bordercolor="rgba(0,0,0,0)",
    ),
)


def styled(fig, **kw):
    layout = {**PLOTLY_LAYOUT, **kw}
    fig.update_layout(**layout)
    fig.update_xaxes(
        showgrid=True, gridcolor=_grid_color, gridwidth=1,
        linecolor=_line_color, zeroline=False,
        title_font=dict(size=12, color=_axis_color),
        tickfont=dict(size=11.5, color=_axis_color),
    )
    fig.update_yaxes(
        showgrid=True, gridcolor=_grid_color, gridwidth=1,
        linecolor=_line_color, zeroline=False,
        title_font=dict(size=12, color=_axis_color),
        tickfont=dict(size=11.5, color=_axis_color),
    )
    return fig


# ==================================================
# HELPER COMPONENTS
# ==================================================

def page_header(badge, title, subtitle):
    st.markdown(f"""
    <div class="page-header">
        <div class="page-header-badge">{badge}</div>
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def section_title(text):
    st.markdown(f'<div class="section-title">{text}</div>', unsafe_allow_html=True)


def kpi(value, label, style="tosca"):
    return f"""
    <div class="kpi-card kpi-{style}">
        <div class="kpi-value">{value}</div>
        <div class="kpi-label">{label}</div>
    </div>
    """


def insight(tag_text, tag_cls, heading, text, card_cls=""):
    cls = f"insight-card {card_cls}" if card_cls else "insight-card"
    return f"""
    <div class="{cls}">
        <div class="insight-tag {tag_cls}">{tag_text}</div>
        <div class="insight-heading">{heading}</div>
        <div class="insight-text">{text}</div>
    </div>
    """


def footer():
    st.markdown("""
    <div class="dashboard-footer">
        <div class="ft-main">Diabetes Risk Analysis Dashboard</div>
        <div class="ft-sub">Capstone Project · Coding Camp powered by DBS Foundation · Built with Streamlit & Plotly</div>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():
    return pd.read_csv("clean_diabetes_modeling_ready.csv")

df = load_data()

# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div><span class="brand-dot"></span><span class="brand-name">DiabeSense</span></div>
        <div class="brand-sub">Risk Analytics Platform</div>
    </div>
    <div class="sidebar-divider"></div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Navigation",
        [
            "Overview",
            "Risk Factors",
            "Metabolic Risk",
            "Lifestyle Analysis",
            "Socioeconomic Analysis",
        ],
        label_visibility="collapsed",
    )

    st.markdown(f"""
    <div class="sidebar-info">
        <div class="si-label">Dataset</div>
        <div class="si-row">
            <b>{len(df):,}</b> responden &nbsp;·&nbsp; <b>{len(df.columns)}</b> variabel
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Theme Toggle (top-right corner) ──
toggle_icon = "☀️" if is_dark else "🌙"
with st.sidebar:
    with st.container():
        st.markdown('<div class="theme-btn-wrap">', unsafe_allow_html=True)
        if st.button(toggle_icon, key="theme_toggle"):
            st.session_state.dark_mode = not st.session_state.dark_mode
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ==================================================
# PAGE: OVERVIEW
# ==================================================

if menu == "Overview":

    page_header(
        "Dashboard",
        "Diabetes Risk Overview",
        "Ringkasan analitik komprehensif terhadap faktor risiko diabetes berdasarkan data klinis, metabolik, gaya hidup, dan sosial ekonomi."
    )

    # ── KPI ──
    total = len(df)
    diabetes = df["Diabetes_binary"].sum()
    non_diabetes = total - diabetes
    prevalence = diabetes / total * 100

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    with c1:
        st.markdown(kpi(f"{total:,}", "Total Responden", "tosca"), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi(f"{diabetes:,}", "Kasus Diabetes", "mint"), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi(f"{non_diabetes:,}", "Non Diabetes", "tosca"), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi(f"{prevalence:.1f}%", "Prevalensi Diabetes", "mint"), unsafe_allow_html=True)

    # ── Executive Summary ──
    st.markdown("""
    <div class="exec-summary">
        <div class="exec-label">Executive Summary</div>
        <div class="exec-text">
            Dari <b>64.834</b> responden, prevalensi diabetes mencapai sekitar <b>52%</b>.
            Faktor yang paling berkaitan dengan diabetes adalah <b>kondisi kesehatan umum,
            hipertensi, BMI, usia, dan faktor metabolik</b>. Risiko diabetes meningkat
            seiring bertambahnya jumlah komorbiditas dan memburuknya gaya hidup.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Key Findings ──
    section_title("Key Findings")

    f1, f2, f3 = st.columns(3, gap="medium")
    with f1:
        st.markdown(insight(
            "Critical", "tag-critical",
            "Risiko Metabolik Tinggi",
            "Individu dengan skor metabolik 4 memiliki prevalensi diabetes hingga <b>84%</b>.",
            "danger"
        ), unsafe_allow_html=True)
    with f2:
        st.markdown(insight(
            "Warning", "tag-warning",
            "Disparitas Pendapatan",
            "Kelompok pendapatan terendah memiliki prevalensi diabetes hampir <b>2× lipat</b> kelompok tertinggi.",
            "warn"
        ), unsafe_allow_html=True)
    with f3:
        st.markdown(insight(
            "Insight", "tag-insight",
            "Gaya Hidup Protektif",
            "Aktivitas fisik dan konsumsi sayuran berkaitan dengan prevalensi diabetes yang <b>lebih rendah</b>.",
            "ok"
        ), unsafe_allow_html=True)

    # ── Distribution ──
    section_title("Distribusi Diabetes")

    target = df["Diabetes_binary"].value_counts().reset_index()
    target.columns = ["Status", "Jumlah"]
    target["Status"] = target["Status"].map({0: "Non Diabetes", 1: "Diabetes"})

    fig = px.pie(
        target, names="Status", values="Jumlah", hole=0.6,
        color_discrete_sequence=[TEAL, "#4ADE80"],
    )
    fig.update_traces(
        textinfo="percent+label",
        textfont_size=13, textfont_family="Plus Jakarta Sans",
        marker=dict(line=dict(color="#111827" if is_dark else "#FFFFFF", width=2.5)),
        hovertemplate="<b>%{label}</b><br>Jumlah: %{value:,}<br>Persentase: %{percent}<extra></extra>",
    )
    styled(fig, title_text="", showlegend=True, height=400)

    st.plotly_chart(fig, use_container_width=True)

    # ── Preview ──
    section_title("Dataset Preview")
    st.dataframe(df.head(), use_container_width=True)


# ==================================================
# PAGE: RISK FACTORS
# ==================================================

elif menu == "Risk Factors":

    page_header(
        "Analysis",
        "Risk Factors",
        "Identifikasi dan peringkat faktor risiko utama yang paling berkorelasi dengan diabetes."
    )

    risk_data = pd.DataFrame({
        "Feature": ["GenHlth", "HighBP", "BMI", "HighChol", "Age", "DiffWalk"],
        "Correlation": [0.4076, 0.3815, 0.2934, 0.2892, 0.2787, 0.2726]
    })

    # ── Top 3 KPI ──
    section_title("Top Risk Factors")

    t1, t2, t3 = st.columns(3, gap="medium")
    top3 = risk_data.sort_values("Correlation", ascending=False).head(3)
    styles = ["tosca", "mint", "tosca"]
    cols = [t1, t2, t3]

    for i, (_, row) in enumerate(top3.iterrows()):
        with cols[i]:
            rank_label = f"#{i+1} — {row['Feature']}"
            st.markdown(kpi(f"{row['Correlation']:.4f}", rank_label, styles[i]),
                        unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # ── Bar chart ──
    section_title("Korelasi Faktor Risiko terhadap Diabetes")

    risk_sorted = risk_data.sort_values("Correlation", ascending=True)

    fig = go.Figure(go.Bar(
        x=risk_sorted["Correlation"],
        y=risk_sorted["Feature"],
        orientation="h",
        marker=dict(
            color=risk_sorted["Correlation"],
            colorscale=[[0, TEAL_LIGHT], [0.5, TEAL], [1, TEAL_DARK]],
            cornerradius=4,
            line=dict(width=0),
        ),
        text=[f"{v:.4f}" for v in risk_sorted["Correlation"]],
        textposition="outside",
        textfont=dict(size=12.5, color=_bar_text_color, family="Plus Jakarta Sans"),
        hovertemplate="<b>%{y}</b><br>Correlation: %{x:.4f}<extra></extra>",
    ))
    styled(fig, title_text="", yaxis_title="", xaxis_title="Correlation Coefficient",
           height=380, bargap=0.25)

    st.plotly_chart(fig, use_container_width=True)

    # ── Table ──
    section_title("Risk Factor Ranking")
    st.dataframe(risk_data.sort_values("Correlation", ascending=False), use_container_width=True)

    # ── Insight ──
    st.markdown(insight(
        "Insight", "tag-insight",
        "Interpretasi Faktor Risiko",
        "Faktor yang memiliki hubungan paling kuat dengan diabetes adalah: "
        "<b>GenHlth</b> (kondisi kesehatan umum), <b>HighBP</b> (hipertensi), "
        "<b>BMI</b>, <b>HighChol</b> (kolesterol tinggi), <b>Age</b> (usia), "
        "dan <b>DiffWalk</b> (kesulitan berjalan). Pengelolaan kesehatan umum dan tekanan darah "
        "merupakan prioritas utama.",
        "ok"
    ), unsafe_allow_html=True)


# ==================================================
# PAGE: METABOLIC RISK
# ==================================================

elif menu == "Metabolic Risk":

    page_header(
        "Analysis",
        "Metabolic Risk",
        "Hubungan antara skor risiko metabolik (komorbiditas) dengan prevalensi diabetes."
    )

    prevalence_data = pd.DataFrame({
        "Score": [0, 1, 2, 3, 4],
        "Prevalence": [19.09, 46.19, 69.45, 77.97, 84.02]
    })

    # ── Score KPI row ──
    section_title("Prevalensi per Skor Metabolik")

    m_cols = st.columns(5, gap="small")
    sc_styles = ["tosca", "mint", "tosca", "mint", "tosca"]

    for i, row in prevalence_data.iterrows():
        with m_cols[i]:
            st.markdown(kpi(
                f"{row['Prevalence']:.1f}%",
                f"Skor {int(row['Score'])}",
                sc_styles[i]
            ), unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # ── Prevalence Line ──
    section_title("Tren Prevalensi Diabetes")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=prevalence_data["Score"], y=prevalence_data["Prevalence"],
        mode="lines+markers",
        line=dict(color=TEAL_DARK, width=3, shape="spline"),
        marker=dict(size=10, color=TEAL, line=dict(color="#FFF", width=2)),
        fill="tozeroy",
        fillcolor="rgba(0,191,166,0.07)",
        hovertemplate="<b>Skor %{x}</b><br>Prevalensi: %{y:.2f}%<extra></extra>",
    ))
    styled(fig, title_text="Prevalensi Diabetes vs Metabolic Risk Score",
           xaxis_title="Metabolic Risk Score", yaxis_title="Prevalensi (%)", height=420)
    fig.update_xaxes(dtick=1)

    st.plotly_chart(fig, use_container_width=True)

    # ── Distribution ──
    section_title("Distribusi Metabolic Risk Score")

    metabolic_dist = (
        df["metabolic_risk_score"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    metabolic_dist.columns = ["Score", "Jumlah"]

    fig2 = px.bar(metabolic_dist, x="Score", y="Jumlah",
                  color_discrete_sequence=[TEAL])
    fig2.update_traces(
        marker_line_width=0,
        marker_cornerradius=4,
        texttemplate="%{y:,}", textposition="outside",
        textfont=dict(size=11.5, family="Plus Jakarta Sans"),
        hovertemplate="<b>Skor %{x}</b><br>Jumlah: %{y:,}<extra></extra>",
    )
    styled(fig2, title_text="", xaxis_title="Metabolic Risk Score",
           yaxis_title="Jumlah Responden", height=380)
    fig2.update_xaxes(dtick=1)

    st.plotly_chart(fig2, use_container_width=True)

    # ── Insights ──
    i1, i2 = st.columns(2, gap="medium")
    with i1:
        st.markdown(insight(
            "Critical", "tag-critical",
            "Peningkatan Risiko Tajam",
            "Risiko diabetes meningkat tajam seiring bertambahnya jumlah komorbiditas metabolik. "
            "Individu dengan skor <b>4</b> memiliki prevalensi diabetes lebih dari <b>84%</b>.",
            "danger"
        ), unsafe_allow_html=True)
    with i2:
        st.markdown(insight(
            "Insight", "tag-insight",
            "Proteksi Metabolik",
            "Individu tanpa komorbiditas metabolik (skor 0) memiliki prevalensi hanya <b>19.09%</b>, "
            "menunjukkan pentingnya pengelolaan faktor metabolik secara komprehensif.",
            "ok"
        ), unsafe_allow_html=True)


# ==================================================
# PAGE: LIFESTYLE ANALYSIS
# ==================================================

elif menu == "Lifestyle Analysis":

    page_header(
        "Analysis",
        "Lifestyle Factors",
        "Dampak gaya hidup — aktivitas fisik, konsumsi sayur, dan pola hidup — terhadap risiko diabetes."
    )

    # ── Distribution ──
    section_title("Distribusi Lifestyle Risk Score")

    lifestyle_dist = (
        df["lifestyle_risk_score"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    lifestyle_dist.columns = ["Score", "Jumlah"]

    fig1 = px.bar(lifestyle_dist, x="Score", y="Jumlah",
                  color_discrete_sequence=[TEAL])
    fig1.update_traces(
        marker_line_width=0, marker_cornerradius=4,
        texttemplate="%{y:,}", textposition="outside",
        textfont=dict(size=11.5, family="Plus Jakarta Sans"),
        hovertemplate="<b>Skor %{x}</b><br>Jumlah: %{y:,}<extra></extra>",
    )
    styled(fig1, title_text="", xaxis_title="Lifestyle Risk Score",
           yaxis_title="Jumlah Responden", height=380)
    fig1.update_xaxes(dtick=1)

    st.plotly_chart(fig1, use_container_width=True)

    # ── Prevalence ──
    section_title("Tren Prevalensi vs Lifestyle Risk")

    lifestyle_prev = pd.DataFrame({
        "Score": [0, 1, 2, 3],
        "Prevalence": [38.39, 48.78, 55.54, 59.51]
    })

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=lifestyle_prev["Score"], y=lifestyle_prev["Prevalence"],
        mode="lines+markers",
        line=dict(color=TEAL_DARK, width=3, shape="spline"),
        marker=dict(size=10, color=TEAL, line=dict(color="#FFF", width=2)),
        fill="tozeroy",
        fillcolor="rgba(0,191,166,0.07)",
        hovertemplate="<b>Skor %{x}</b><br>Prevalensi: %{y:.2f}%<extra></extra>",
    ))
    styled(fig2, title_text="Prevalensi Diabetes vs Lifestyle Risk Score",
           xaxis_title="Lifestyle Risk Score", yaxis_title="Prevalensi (%)", height=420)
    fig2.update_xaxes(dtick=1)

    st.plotly_chart(fig2, use_container_width=True)

    # ── Activity Metrics ──
    section_title("Aktivitas Fisik & Prevalensi Diabetes")

    activity = df.groupby("PhysActivity")["Diabetes_binary"].mean() * 100

    l1, l2 = st.columns(2, gap="medium")
    with l1:
        st.markdown(kpi(f"{activity[0]:.1f}%", "Tanpa Aktivitas Fisik", "mint"),
                    unsafe_allow_html=True)
    with l2:
        st.markdown(kpi(f"{activity[1]:.1f}%", "Aktif Berolahraga", "tosca"),
                    unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    st.markdown(insight(
        "Insight", "tag-insight",
        "Pengaruh Gaya Hidup",
        "Aktivitas fisik dan konsumsi sayuran berkaitan dengan prevalensi diabetes yang lebih rendah. "
        "Sebaliknya, perilaku hidup tidak sehat meningkatkan risiko diabetes. "
        "Intervensi gaya hidup merupakan strategi pencegahan yang efektif dan dapat dimodifikasi.",
        "ok"
    ), unsafe_allow_html=True)


# ==================================================
# PAGE: SOCIOECONOMIC ANALYSIS
# ==================================================

elif menu == "Socioeconomic Analysis":

    page_header(
        "Analysis",
        "Socioeconomic Factors",
        "Hubungan antara faktor sosial ekonomi — pendapatan dan akses layanan kesehatan — dengan prevalensi diabetes."
    )

    # ── Income KPI ──
    section_title("Pendapatan & Prevalensi Diabetes")

    income_prev = pd.DataFrame({
        "Income": [1, 2, 3, 4, 5, 6, 7, 8],
        "Prevalence": [65.99, 68.61, 64.21, 60.89, 56.23, 51.43, 46.08, 34.85]
    })

    k1, k2, k3 = st.columns(3, gap="medium")
    with k1:
        st.markdown(kpi("68.61%", "Pendapatan Terendah (Lv.2)", "mint"),
                    unsafe_allow_html=True)
    with k2:
        st.markdown(kpi("34.85%", "Pendapatan Tertinggi (Lv.8)", "tosca"),
                    unsafe_allow_html=True)
    with k3:
        st.markdown(kpi(f"{68.61-34.85:.1f}%", "Kesenjangan Prevalensi", "mint"),
                    unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # ── Income line ──
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=income_prev["Income"], y=income_prev["Prevalence"],
        mode="lines+markers",
        line=dict(color=TEAL_DARK, width=3, shape="spline"),
        marker=dict(size=10, color=TEAL, line=dict(color="#FFF", width=2)),
        fill="tozeroy",
        fillcolor="rgba(0,191,166,0.07)",
        hovertemplate="<b>Tingkat Pendapatan %{x}</b><br>Prevalensi: %{y:.2f}%<extra></extra>",
    ))
    styled(fig, title_text="Prevalensi Diabetes Berdasarkan Tingkat Pendapatan",
           xaxis_title="Tingkat Pendapatan (1 = Terendah, 8 = Tertinggi)",
           yaxis_title="Prevalensi (%)", height=420)
    fig.update_xaxes(dtick=1)

    st.plotly_chart(fig, use_container_width=True)

    # ── Healthcare cost barrier ──
    section_title("Hambatan Biaya Kesehatan")

    nodoc = df.groupby("NoDocbcCost")["Diabetes_binary"].mean().reset_index()
    nodoc["Diabetes_binary"] *= 100
    nodoc["NoDocbcCost"] = nodoc["NoDocbcCost"].map({
        0: "Tidak Ada Hambatan Biaya",
        1: "Terkendala Biaya"
    })

    fig2 = px.bar(
        nodoc, x="NoDocbcCost", y="Diabetes_binary",
        color="NoDocbcCost",
        color_discrete_sequence=[TEAL, "#4ADE80"],
    )
    fig2.update_traces(
        marker_line_width=0, marker_cornerradius=4,
        texttemplate="%{y:.1f}%", textposition="outside",
        textfont=dict(size=13, family="Plus Jakarta Sans", color=_bar_text_color),
        hovertemplate="<b>%{x}</b><br>Prevalensi: %{y:.2f}%<extra></extra>",
    )
    styled(fig2, title_text="", xaxis_title="", yaxis_title="Prevalensi (%)",
           showlegend=False, height=380)

    st.plotly_chart(fig2, use_container_width=True)

    # ── Insights ──
    s1, s2 = st.columns(2, gap="medium")
    with s1:
        st.markdown(insight(
            "Warning", "tag-warning",
            "Disparitas Pendapatan",
            "Prevalensi diabetes cenderung lebih tinggi pada kelompok berpendapatan rendah. "
            "Kelompok pendapatan level 2 memiliki prevalensi <b>68.61%</b>, hampir dua kali lipat "
            "dibandingkan kelompok tertinggi (<b>34.85%</b>).",
            "warn"
        ), unsafe_allow_html=True)
    with s2:
        st.markdown(insight(
            "Insight", "tag-insight",
            "Akses Kesehatan",
            "Faktor ekonomi dan akses kesehatan berperan penting dalam pencegahan diabetes. "
            "Individu yang terkendala biaya untuk mengakses layanan dokter menunjukkan pola "
            "risiko yang perlu diperhatikan dalam kebijakan kesehatan publik.",
            "ok"
        ), unsafe_allow_html=True)


# ==================================================
# FOOTER
# ==================================================

footer()