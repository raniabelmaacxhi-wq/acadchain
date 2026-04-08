"""
╔══════════════════════════════════════════════════════════════╗
║   ACADCHAIN — Interface Streamlit                            ║
║   Fichier  : app.py                                          ║
║   Auteur   : Ranya Belmaachi                                 ║
║   Stack    : Streamlit · Python · blockchain.py              ║
║   Lancer   : streamlit run app.py                            ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import json
from datetime import date

# ── Import du module blockchain local ─────────────────────────
from blockchain import Blockchain

# ══════════════════════════════════════════════════════════════
#   CONFIGURATION STREAMLIT
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AcadChain · Présences",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════════
#   CSS — THÈME CLAIR PREMIUM
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700;900&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; color: #1a1a2e; }

/* ── FOND IVOIRE CHAUD ─────────────────────────────────── */
.stApp {
    background: linear-gradient(160deg, #fefcf8 0%, #f8f4ee 40%, #f2ede6 100%);
}

/* ── SIDEBAR MARINE ────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 60%, #0f3460 100%) !important;
    border-right: none !important;
    box-shadow: 4px 0 24px rgba(26,26,46,0.15);
}
[data-testid="stSidebar"] * { color: #e8e0d4 !important; }
[data-testid="stSidebar"] .stRadio label {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 10px !important; padding: 10px 14px !important;
    margin-bottom: 6px !important; cursor: pointer !important;
    transition: all 0.2s !important; font-size: 0.88rem !important; font-weight: 500 !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,200,100,0.1) !important;
    border-color: rgba(255,200,100,0.3) !important;
}

/* ── HERO BANNER ───────────────────────────────────────── */
.hero-wrap {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-radius: 24px; padding: 40px 48px; margin-bottom: 32px;
    position: relative; overflow: hidden;
    box-shadow: 0 20px 60px rgba(26,26,46,0.2);
}
.hero-wrap::before {
    content:''; position:absolute; top:-60px; right:-60px;
    width:280px; height:280px;
    background: radial-gradient(circle, rgba(255,200,100,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-wrap::after {
    content:''; position:absolute; bottom:-40px; left:20%;
    width:200px; height:200px;
    background: radial-gradient(circle, rgba(100,180,255,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-eyebrow {
    font-size:0.72rem; font-weight:600; letter-spacing:3px;
    text-transform:uppercase; color:#ffc864; margin-bottom:10px;
    display:flex; align-items:center; gap:8px;
}
.hero-eyebrow::before {
    content:''; display:inline-block; width:24px; height:2px;
    background:#ffc864; border-radius:2px;
}
.hero-title {
    font-family:'Playfair Display',serif; font-size:3rem;
    font-weight:900; color:#fff; line-height:1.1; margin:0 0 12px; letter-spacing:-1px;
}
.hero-title .accent { color:#ffc864; }
.hero-subtitle {
    font-size:1rem; color:rgba(255,255,255,0.55);
    max-width:480px; line-height:1.6; font-weight:300; margin:0;
}
.hero-badges { display:flex; gap:10px; margin-top:24px; flex-wrap:wrap; }
.hero-badge {
    background:rgba(255,255,255,0.07); border:1px solid rgba(255,255,255,0.12);
    border-radius:20px; padding:5px 14px; font-size:0.75rem;
    color:rgba(255,255,255,0.65); font-weight:500;
}
.hero-badge span { color:#ffc864; }

/* ── METRIC CARDS ──────────────────────────────────────── */
.metric-row { display:flex; gap:16px; margin-bottom:28px; flex-wrap:wrap; }
.metric-card {
    flex:1; min-width:140px; background:#fff;
    border:1px solid rgba(26,26,46,0.08); border-radius:16px;
    padding:20px 22px; position:relative; overflow:hidden;
    box-shadow:0 4px 16px rgba(26,26,46,0.06); transition:all 0.2s;
}
.metric-card:hover { transform:translateY(-2px); box-shadow:0 8px 28px rgba(26,26,46,0.1); }
.metric-card::before {
    content:''; position:absolute; top:0; left:0; right:0;
    height:3px; border-radius:16px 16px 0 0;
}
.metric-card.blue::before  { background:linear-gradient(90deg,#4f8ef7,#7ab3ff); }
.metric-card.green::before { background:linear-gradient(90deg,#22c55e,#4ade80); }
.metric-card.red::before   { background:linear-gradient(90deg,#ef4444,#f87171); }
.metric-card.amber::before { background:linear-gradient(90deg,#f59e0b,#fbbf24); }
.metric-icon { font-size:1.8rem; margin-bottom:10px; line-height:1; }
.metric-val  { font-family:'Playfair Display',serif; font-size:2.2rem; font-weight:700; color:#1a1a2e; line-height:1; margin-bottom:4px; }
.metric-lbl  { font-size:0.75rem; color:#8890a4; font-weight:500; text-transform:uppercase; letter-spacing:1px; }

/* ── SECTION TITLES ────────────────────────────────────── */
.sec-title {
    font-family:'Playfair Display',serif; font-size:1.4rem;
    font-weight:700; color:#1a1a2e; margin:28px 0 16px;
    display:flex; align-items:center; gap:10px;
}
.sec-title::after {
    content:''; flex:1; height:1px;
    background:linear-gradient(90deg,rgba(26,26,46,0.12),transparent); margin-left:8px;
}

/* ── BLOC CARDS ────────────────────────────────────────── */
.bloc-wrap {
    background:#fff; border:1px solid rgba(26,26,46,0.08);
    border-radius:16px; padding:20px 24px; margin-bottom:12px;
    box-shadow:0 2px 12px rgba(26,26,46,0.05); transition:all 0.2s;
    position:relative; overflow:hidden;
}
.bloc-wrap:hover { box-shadow:0 6px 24px rgba(26,26,46,0.1); transform:translateY(-1px); }
.bloc-wrap::before {
    content:''; position:absolute; left:0; top:0; bottom:0;
    width:4px; border-radius:4px 0 0 4px;
}
.bloc-wrap.normal::before  { background:linear-gradient(180deg,#4f8ef7,#7ab3ff); }
.bloc-wrap.genesis::before { background:linear-gradient(180deg,#22c55e,#4ade80); }
.bloc-wrap.error::before   { background:linear-gradient(180deg,#ef4444,#f87171); }

.bloc-header { display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:14px; }
.bloc-num { font-family:'Playfair Display',serif; font-size:1.1rem; font-weight:700; color:#1a1a2e; }
.bloc-ts  { font-size:0.75rem; color:#8890a4; font-family:'DM Mono',monospace; background:rgba(26,26,46,0.04); padding:3px 10px; border-radius:20px; }

.bloc-pills { display:flex; gap:6px; flex-wrap:wrap; margin-bottom:12px; }
.pill       { font-size:0.72rem; font-weight:600; padding:3px 10px; border-radius:20px; letter-spacing:0.3px; }
.pill-blue  { background:#eff6ff; color:#3b82f6; border:1px solid #bfdbfe; }
.pill-green { background:#f0fdf4; color:#16a34a; border:1px solid #bbf7d0; }
.pill-red   { background:#fef2f2; color:#dc2626; border:1px solid #fecaca; }
.pill-amber { background:#fffbeb; color:#d97706; border:1px solid #fde68a; }
.pill-gray  { background:#f8fafc; color:#64748b; border:1px solid #e2e8f0; }
.pill-gold  { background:#fefce8; color:#92400e; border:1px solid #fde68a; }

.hash-box   { background:rgba(26,26,46,0.03); border:1px solid rgba(26,26,46,0.07); border-radius:8px; padding:10px 14px; font-family:'DM Mono',monospace; font-size:0.68rem; color:#4f8ef7; word-break:break-all; line-height:1.6; }
.hash-label { font-size:0.68rem; font-weight:600; color:#8890a4; text-transform:uppercase; letter-spacing:1.2px; margin-bottom:4px; margin-top:10px; }
.hash-prev  { color:#aab4c8; }

/* ── VALIDITY BANNERS ──────────────────────────────────── */
.banner-ok  { background:linear-gradient(135deg,#f0fdf4,#dcfce7); border:1px solid #86efac; border-radius:14px; padding:16px 22px; display:flex; align-items:center; gap:12px; margin:14px 0; }
.banner-ok  .b-icon  { font-size:1.6rem; }
.banner-ok  .b-title { font-weight:700; color:#15803d; font-size:1rem; }
.banner-ok  .b-sub   { color:#16a34a; font-size:0.82rem; margin-top:2px; }
.banner-err { background:linear-gradient(135deg,#fef2f2,#fee2e2); border:1px solid #fca5a5; border-radius:14px; padding:16px 22px; display:flex; align-items:center; gap:12px; margin:14px 0; }
.banner-err .b-icon  { font-size:1.6rem; }
.banner-err .b-title { font-weight:700; color:#dc2626; font-size:1rem; }
.banner-err .b-sub   { color:#ef4444; font-size:0.82rem; margin-top:2px; }

/* ── TAUX BAR ──────────────────────────────────────────── */
.taux-bar-wrap { background:#fff; border:1px solid rgba(26,26,46,0.08); border-radius:16px; padding:20px 24px; margin:16px 0; box-shadow:0 2px 8px rgba(26,26,46,0.04); }
.taux-label    { font-size:0.78rem; font-weight:600; color:#8890a4; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px; }
.taux-val      { font-family:'Playfair Display',serif; font-size:3rem; font-weight:700; line-height:1; margin-bottom:12px; }
.taux-track    { background:rgba(26,26,46,0.07); border-radius:99px; height:10px; overflow:hidden; }
.taux-fill     { height:100%; border-radius:99px; }

/* ── PRESENCE ROWS ─────────────────────────────────────── */
.prow          { display:flex; align-items:center; background:#fff; border:1px solid rgba(26,26,46,0.07); border-radius:10px; padding:12px 16px; margin-bottom:8px; gap:12px; transition:all 0.15s; }
.prow:hover    { box-shadow:0 4px 12px rgba(26,26,46,0.08); transform:translateX(2px); }
.prow-present  { border-left:3px solid #22c55e; }
.prow-absent   { border-left:3px solid #ef4444; }
.prow-retard   { border-left:3px solid #f59e0b; }

/* ── STEP CHECKS ───────────────────────────────────────── */
.step-check { display:flex; align-items:center; gap:10px; padding:10px 14px; border-radius:10px; margin-bottom:6px; font-size:0.85rem; font-weight:500; }
.step-ok    { background:#f0fdf4; color:#15803d; border:1px solid #bbf7d0; }
.step-err   { background:#fef2f2; color:#dc2626; border:1px solid #fecaca; }

/* ── INFO BOX ──────────────────────────────────────────── */
.info-box { background:linear-gradient(135deg,#eff6ff,#f0f9ff); border:1px solid #bae6fd; border-radius:12px; padding:14px 18px; font-size:0.85rem; color:#0369a1; line-height:1.6; margin-bottom:20px; }

/* ── CHAIN ARROW ───────────────────────────────────────── */
.chain-arrow { text-align:center; color:#cbd5e1; font-size:1.1rem; margin:2px 0; letter-spacing:2px; }

/* ── SIDEBAR LOGO ──────────────────────────────────────── */
.sb-logo      { text-align:center; padding:20px 16px 24px; border-bottom:1px solid rgba(255,255,255,0.07); margin-bottom:16px; }
.sb-logo-icon { font-size:2.4rem; margin-bottom:6px; }
.sb-logo-name { font-family:'Playfair Display',serif !important; font-size:1.3rem !important; font-weight:900 !important; color:#fff !important; letter-spacing:-0.5px; }
.sb-logo-name span { color:#ffc864 !important; }
.sb-logo-sub  { font-size:0.7rem !important; color:rgba(255,255,255,0.35) !important; letter-spacing:2px; text-transform:uppercase; margin-top:4px; }

.chain-status { background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.08); border-radius:12px; padding:16px; margin:12px 0; }
.cs-row       { display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; }
.cs-label     { font-size:0.72rem; color:rgba(255,255,255,0.4); text-transform:uppercase; letter-spacing:1px; }
.cs-val       { font-size:0.9rem; font-weight:700; color:#fff; font-family:'DM Mono',monospace; }
.cs-valid     { color:#4ade80 !important; }
.cs-invalid   { color:#f87171 !important; }

/* ── STREAMLIT OVERRIDES ───────────────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, #1a1a2e, #16213e) !important;
    color: #ffc864 !important; border: none !important;
    border-radius: 10px !important; font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: 10px 24px !important; letter-spacing: 0.3px !important;
    transition: all 0.2s !important; box-shadow: 0 4px 14px rgba(26,26,46,0.2) !important;
}
.stButton > button:hover { transform:translateY(-2px) !important; box-shadow:0 8px 24px rgba(26,26,46,0.25) !important; }
.stTextInput > label, .stSelectbox > label, .stDateInput > label, .stTextArea > label, .stNumberInput > label {
    font-weight:600 !important; color:#1a1a2e !important; font-size:0.85rem !important;
}
.stTextInput > div > div > input, .stTextArea > div > div > textarea {
    border-radius:10px !important; border:1.5px solid rgba(26,26,46,0.12) !important;
    font-family:'DM Sans',sans-serif !important; color:#1a1a2e !important; background:#fafaf8 !important;
}
div[data-baseweb="select"] > div {
    border-radius:10px !important; border:1.5px solid rgba(26,26,46,0.12) !important; background:#fafaf8 !important;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#   INITIALISATION SESSION STATE
# ══════════════════════════════════════════════════════════════
if "bc" not in st.session_state:
    st.session_state.bc = Blockchain()

bc = st.session_state.bc

# ── Calcul des statistiques globales ──────────────────────────
stats     = bc.statistiques()
nb_total  = stats["total"]
nb_p      = stats["presents"]
nb_a      = stats["absents"]
nb_r      = stats["retards"]
taux      = stats["taux"]
valide, _ = bc.verifier_chaine()
coul_taux = "#22c55e" if taux >= 75 else "#f59e0b" if taux >= 50 else "#ef4444"


# ══════════════════════════════════════════════════════════════
#   SIDEBAR — NAVIGATION
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
        <div class="sb-logo-icon">🎓</div>
        <div class="sb-logo-name">Acad<span>Chain</span></div>
        <div class="sb-logo-sub">Blockchain · Présences</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio("Navigation", [
        "🏠  Tableau de bord",
        "📝  Enregistrer une présence",
        "🔍  Vérifier l'authenticité",
        "⛓   Explorer la blockchain",
        "📊  Statistiques & rapports",
        "🛡   Valider l'intégrité"
    ], label_visibility="collapsed")

    st.markdown(f"""
    <div class="chain-status">
        <div class="cs-row"><span class="cs-label">Blocs</span><span class="cs-val">{len(bc)}</span></div>
        <div class="cs-row"><span class="cs-label">Présences</span><span class="cs-val">{nb_total}</span></div>
        <div class="cs-row"><span class="cs-label">Taux</span><span class="cs-val">{taux}%</span></div>
        <div class="cs-row">
            <span class="cs-label">Intégrité</span>
            <span class="cs-val {'cs-valid' if valide else 'cs-invalid'}">
                {'✅ Valide' if valide else '❌ Compromise'}
            </span>
        </div>
    </div>
    <div style="margin-top:16px;padding:12px 14px;border-radius:10px;
    background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.06)">
        <div style="font-size:0.68rem;color:rgba(255,255,255,0.25);
        text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px">Stack technique</div>
        <div style="font-size:0.78rem;color:rgba(255,255,255,0.45);line-height:2">
            🐍 Python 3.x<br>⚡ Streamlit<br>🔐 hashlib · SHA-256<br>
            📦 JSON Storage<br>🧱 blockchain.py<br>👩‍💻 Ranya Belmaachi
        </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#   HELPER — Rendu d'un bloc présence
# ══════════════════════════════════════════════════════════════
def pill_statut(statut: str) -> str:
    """Retourne la classe CSS de la pill selon le statut."""
    if "Présent" in statut: return "pill-green"
    if "Absent"  in statut: return "pill-red"
    return "pill-amber"

def render_bloc(b, show_hash=True):
    """Affiche un bloc présence en HTML."""
    d = b.donnees
    s = d.get("statut", "")
    p = pill_statut(s)
    hash_section = f"""
        <div class="hash-label">🔗 Hash précédent</div>
        <div class="hash-box hash-prev">{b.hash_precedent}</div>
        <div class="hash-label">🔐 Hash SHA-256</div>
        <div class="hash-box">{b.hash}</div>
    """ if show_hash else ""

    st.markdown(f"""
    <div class="bloc-wrap normal">
        <div class="bloc-header">
            <div class="bloc-num">🧱 Bloc #{b.index}</div>
            <div class="bloc-ts">{b.timestamp}</div>
        </div>
        <div class="bloc-pills">
            <span class="pill pill-blue">🎓 {d.get('etudiant','—')}</span>
            <span class="pill pill-gray">🪪 {d.get('id_etudiant','—')}</span>
            <span class="pill pill-blue">📚 {d.get('matiere','—')}</span>
            <span class="pill {p}">{s}</span>
            <span class="pill pill-gray">📅 {d.get('date','—')}</span>
            <span class="pill pill-gray">🏫 {d.get('filiere','—')}</span>
            <span class="pill pill-gray">👨‍🏫 {d.get('professeur','—')}</span>
        </div>
        {hash_section}
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#   PAGE : TABLEAU DE BORD
# ══════════════════════════════════════════════════════════════
if "Tableau" in page:

    st.markdown(f"""
    <div class="hero-wrap">
        <div class="hero-eyebrow">Système de registre sécurisé</div>
        <h1 class="hero-title">Acad<span class="accent">Chain</span><br>Présences</h1>
        <p class="hero-subtitle">
            Registre de présences étudiantes sécurisé par la technologie blockchain
            — immuable, vérifiable et transparent.
        </p>
        <div class="hero-badges">
            <span class="hero-badge">🔗 <span>{len(bc)}</span> blocs</span>
            <span class="hero-badge">👥 <span>{nb_total}</span> présences</span>
            <span class="hero-badge">🛡 SHA-256 · hashlib</span>
            <span class="hero-badge">{'✅ Chaîne intègre' if valide else '❌ Chaîne compromise'}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Métriques
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-card blue">
            <div class="metric-icon">🔗</div>
            <div class="metric-val">{len(bc)}</div>
            <div class="metric-lbl">Blocs total</div>
        </div>
        <div class="metric-card green">
            <div class="metric-icon">✅</div>
            <div class="metric-val">{nb_p}</div>
            <div class="metric-lbl">Présents</div>
        </div>
        <div class="metric-card red">
            <div class="metric-icon">❌</div>
            <div class="metric-val">{nb_a}</div>
            <div class="metric-lbl">Absents</div>
        </div>
        <div class="metric-card amber">
            <div class="metric-icon">⚠️</div>
            <div class="metric-val">{nb_r}</div>
            <div class="metric-lbl">Retards</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Barre de taux
    st.markdown(f"""
    <div class="taux-bar-wrap">
        <div class="taux-label">📈 Taux de présence global</div>
        <div class="taux-val" style="color:{coul_taux}">{taux}%</div>
        <div class="taux-track">
            <div class="taux-fill" style="width:{taux}%;
            background:linear-gradient(90deg,{coul_taux},{coul_taux}88)"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Derniers enregistrements
    st.markdown('<div class="sec-title">🕐 Derniers enregistrements</div>', unsafe_allow_html=True)
    derniers = list(reversed(bc.presences()))[:5]
    if not derniers:
        st.info("🎯 Aucune présence enregistrée — utilisez le menu pour commencer.")
    else:
        for b in derniers:
            render_bloc(b)


# ══════════════════════════════════════════════════════════════
#   PAGE : ENREGISTRER UNE PRÉSENCE
# ══════════════════════════════════════════════════════════════
elif "Enregistrer" in page:

    st.markdown("""
    <div class="hero-wrap" style="padding:28px 36px">
        <div class="hero-eyebrow">Nouvelle entrée</div>
        <h1 class="hero-title" style="font-size:2rem">
            📝 Enregistrer<br>une <span class="accent">Présence</span>
        </h1>
        <p class="hero-subtitle" style="font-size:0.9rem">
            Chaque enregistrement génère un bloc SHA-256 immuable dans la chaîne.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("#### 👤 Informations Étudiant")
        nom     = st.text_input("Nom complet", placeholder="Ex : Ranya Belmaachi")
        id_etu  = st.text_input("Numéro étudiant", placeholder="Ex : ETU-2024-042")
        filiere = st.selectbox("🏫 Filière", [
            "Informatique", "Réseaux & Télécoms",
            "Cybersécurité", "Intelligence Artificielle",
            "Génie Logiciel", "Big Data & Cloud"
        ])

    with col2:
        st.markdown("#### 📚 Informations Cours")
        matiere = st.text_input("Module / Matière", placeholder="Ex : Blockchain & Cryptographie")
        prof    = st.text_input("Professeur", placeholder="Ex : Dr. Ahmed Benali")
        salle   = st.text_input("Salle", placeholder="Ex : Amphi B · Salle 204")
        statut  = st.selectbox("📋 Statut de présence", [
            "✅  Présent(e)", "❌  Absent(e)", "⚠️  Retard"
        ])
        date_c = st.date_input("📅 Date du cours", value=date.today())

    remarque = st.text_area("💬 Remarque (optionnel)",
                             placeholder="Justification d'absence, observation...", height=80)
    st.markdown("")

    if st.button("🔗  Créer le bloc et enregistrer dans la Blockchain", use_container_width=True):
        if not nom or not id_etu or not matiere:
            st.error("⚠️ Champs obligatoires : Nom · Numéro étudiant · Matière")
        else:
            nouveau = bc.ajouter_bloc({
                "etudiant"   : nom,
                "id_etudiant": id_etu,
                "filiere"    : filiere,
                "matiere"    : matiere,
                "professeur" : prof,
                "salle"      : salle,
                "statut"     : statut,
                "date"       : str(date_c),
                "remarque"   : remarque
            })
            st.session_state.bc = bc
            st.success(f"🎉 Bloc #{nouveau.index} ajouté avec succès à la chaîne !")
            st.markdown('<div class="sec-title">🔐 Bloc généré</div>', unsafe_allow_html=True)
            render_bloc(nouveau)


# ══════════════════════════════════════════════════════════════
#   PAGE : VÉRIFIER L'AUTHENTICITÉ
# ══════════════════════════════════════════════════════════════
elif "Vérifier" in page:

    st.markdown("""
    <div class="hero-wrap" style="padding:28px 36px">
        <div class="hero-eyebrow">Audit cryptographique</div>
        <h1 class="hero-title" style="font-size:2rem">
            🔍 Vérifier<br>l'<span class="accent">Authenticité</span>
        </h1>
        <p class="hero-subtitle" style="font-size:0.9rem">
            Entrez un hash SHA-256 pour vérifier qu'un enregistrement n'a pas été altéré.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Vérification par hash ──────────────────────────────────
    st.markdown('<div class="sec-title">🔐 Vérification par hash SHA-256</div>', unsafe_allow_html=True)
    hash_input = st.text_input("Hash SHA-256 à vérifier",
                               placeholder="64 caractères hexadécimaux...")

    if st.button("🔍  Vérifier ce hash", use_container_width=True):
        if not hash_input.strip():
            st.warning("⚠️ Entrez un hash à vérifier.")
        else:
            bloc, auth, recalc = bc.verifier_bloc_par_hash(hash_input)

            if not bloc:
                st.error("❌ Aucun bloc trouvé avec ce hash dans la chaîne.")
            else:
                if auth:
                    st.markdown("""
                    <div class="banner-ok">
                        <div class="b-icon">🛡️</div>
                        <div>
                            <div class="b-title">Bloc authentique et intègre</div>
                            <div class="b-sub">Le hash recalculé correspond exactement au hash stocké.</div>
                        </div>
                    </div>""", unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="banner-err">
                        <div class="b-icon">🚨</div>
                        <div>
                            <div class="b-title">Bloc falsifié — Alerte de sécurité !</div>
                            <div class="b-sub">Les données ont été modifiées après enregistrement.</div>
                        </div>
                    </div>""", unsafe_allow_html=True)

                d = bloc.donnees
                st.markdown(f"""
                <div class="bloc-wrap {'normal' if auth else 'error'}">
                    <div class="bloc-header">
                        <div class="bloc-num">🧱 Bloc #{bloc.index}</div>
                        <div class="bloc-ts">{bloc.timestamp}</div>
                    </div>
                    <div class="bloc-pills">
                        <span class="pill pill-blue">🎓 {d.get('etudiant', d.get('message','Genesis'))}</span>
                        <span class="pill {'pill-green' if auth else 'pill-red'}">
                            {'✅ Authentique' if auth else '❌ Falsifié'}
                        </span>
                    </div>
                    <div class="hash-label">📄 Données enregistrées</div>
                    <div class="hash-box" style="color:#374151">{json.dumps(d,ensure_ascii=False,indent=2)}</div>
                    <div class="hash-label">🔐 Hash stocké</div>
                    <div class="hash-box">{bloc.hash}</div>
                    <div class="hash-label">🔄 Hash recalculé</div>
                    <div class="hash-box" style="color:{'#16a34a' if auth else '#dc2626'}">{recalc}</div>
                </div>
                """, unsafe_allow_html=True)

    # ── Recherche par étudiant ─────────────────────────────────
    st.markdown('<div class="sec-title">🔎 Recherche par étudiant</div>', unsafe_allow_html=True)
    nom_rech = st.text_input("Nom de l'étudiant", placeholder="Ex : Ranya")

    if st.button("🔎  Rechercher tous les enregistrements", use_container_width=True):
        if nom_rech:
            res = bc.chercher_etudiant(nom_rech)
            if res:
                st.success(f"✅ {len(res)} enregistrement(s) trouvé(s) pour « {nom_rech} »")
                for b in res:
                    render_bloc(b)
            else:
                st.warning(f"⚠️ Aucun résultat pour « {nom_rech} »")


# ══════════════════════════════════════════════════════════════
#   PAGE : EXPLORER LA BLOCKCHAIN
# ══════════════════════════════════════════════════════════════
elif "Explorer" in page:

    st.markdown("""
    <div class="hero-wrap" style="padding:28px 36px">
        <div class="hero-eyebrow">Explorateur de blocs</div>
        <h1 class="hero-title" style="font-size:2rem">
            ⛓ Explorer la<br><span class="accent">Blockchain</span>
        </h1>
        <p class="hero-subtitle" style="font-size:0.9rem">
            Visualisez chaque maillon de la chaîne avec ses empreintes cryptographiques.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f'<div class="sec-title">⛓ {len(bc)} blocs dans la chaîne</div>', unsafe_allow_html=True)

    for b in bc.chaine:
        d = b.donnees

        if b.index == 0:
            # Bloc Genesis
            st.markdown(f"""
            <div class="bloc-wrap genesis">
                <div class="bloc-header">
                    <div class="bloc-num">🌱 Bloc #0 — Genesis</div>
                    <div class="bloc-ts">{b.timestamp}</div>
                </div>
                <div class="bloc-pills">
                    <span class="pill pill-gold">⭐ Bloc d'origine</span>
                    <span class="pill pill-green">🔒 Immuable</span>
                    <span class="pill pill-gray">v{d.get('version','1.0.0')}</span>
                </div>
                <div class="hash-label">💬 Message</div>
                <div class="hash-box" style="color:#374151">{d.get('message','')}</div>
                <div class="hash-label">🔗 Hash précédent</div>
                <div class="hash-box hash-prev">{'0' * 64}</div>
                <div class="hash-label">🔐 Hash SHA-256</div>
                <div class="hash-box">{b.hash}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            render_bloc(b)

        if b.index < len(bc) - 1:
            st.markdown('<div class="chain-arrow">↕ · · ·</div>', unsafe_allow_html=True)

    # Export JSON
    st.markdown("---")
    st.download_button(
        label       = "📥  Télécharger la Blockchain complète (JSON)",
        data        = bc.exporter_json(),
        file_name   = "acadchain_presences.json",
        mime        = "application/json",
        use_container_width=True
    )


# ══════════════════════════════════════════════════════════════
#   PAGE : STATISTIQUES & RAPPORTS
# ══════════════════════════════════════════════════════════════
elif "Statistiques" in page:

    st.markdown("""
    <div class="hero-wrap" style="padding:28px 36px">
        <div class="hero-eyebrow">Analyse & rapports</div>
        <h1 class="hero-title" style="font-size:2rem">
            📊 Statistiques<br>& <span class="accent">Rapports</span>
        </h1>
        <p class="hero-subtitle" style="font-size:0.9rem">
            Tableau de bord analytique des présences enregistrées dans la blockchain.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if nb_total == 0:
        st.info("📭 Aucune présence enregistrée pour le moment.")
    else:
        # Métriques
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-card blue"><div class="metric-icon">📋</div><div class="metric-val">{nb_total}</div><div class="metric-lbl">Total</div></div>
            <div class="metric-card green"><div class="metric-icon">✅</div><div class="metric-val">{nb_p}</div><div class="metric-lbl">Présents</div></div>
            <div class="metric-card red"><div class="metric-icon">❌</div><div class="metric-val">{nb_a}</div><div class="metric-lbl">Absents</div></div>
            <div class="metric-card amber"><div class="metric-icon">⚠️</div><div class="metric-val">{nb_r}</div><div class="metric-lbl">Retards</div></div>
        </div>
        <div class="taux-bar-wrap">
            <div class="taux-label">📈 Taux de présence global</div>
            <div class="taux-val" style="color:{coul_taux}">{taux}%</div>
            <div class="taux-track">
                <div class="taux-fill" style="width:{taux}%;
                background:linear-gradient(90deg,{coul_taux},{coul_taux}88)"></div>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:6px;font-size:0.72rem;color:#8890a4">
                <span>0%</span><span>25%</span><span>50%</span><span>75%</span><span>100%</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Liste complète
        st.markdown('<div class="sec-title">📋 Liste complète des présences</div>', unsafe_allow_html=True)

        for b in reversed(bc.presences()):
            d = b.donnees
            s = d.get("statut", "")
            cls = "prow-present" if "Présent" in s else "prow-absent" if "Absent" in s else "prow-retard"
            ico = "✅" if "Présent" in s else "❌" if "Absent" in s else "⚠️"

            st.markdown(f"""
            <div class="prow {cls}">
                <div style="flex:0.1;font-size:1.1rem">{ico}</div>
                <div style="flex:1.2">
                    <strong style="color:#1a1a2e;font-size:0.9rem">{d.get('etudiant','')}</strong><br>
                    <span style="color:#8890a4;font-size:0.75rem">{d.get('id_etudiant','')}</span>
                </div>
                <div style="flex:1;color:#374151;font-size:0.85rem">{d.get('matiere','')}</div>
                <div style="flex:0.8;color:#374151;font-size:0.82rem">{d.get('filiere','')}</div>
                <div style="flex:0.6;color:#8890a4;font-size:0.8rem">📅 {d.get('date','')}</div>
                <div style="flex:0.8;font-family:'DM Mono';font-size:0.65rem;color:#94a3b8">
                    #{b.index} {b.hash[:10]}…
                </div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#   PAGE : VALIDER L'INTÉGRITÉ
# ══════════════════════════════════════════════════════════════
elif "Valider" in page:

    st.markdown("""
    <div class="hero-wrap" style="padding:28px 36px">
        <div class="hero-eyebrow">Audit de sécurité</div>
        <h1 class="hero-title" style="font-size:2rem">
            🛡 Valider<br>l'<span class="accent">Intégrité</span>
        </h1>
        <p class="hero-subtitle" style="font-size:0.9rem">
            Vérification cryptographique complète de chaque maillon de la chaîne.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <strong>💡 Comment fonctionne la validation ?</strong><br>
        Pour chaque bloc, le système <strong>recalcule le hash SHA-256</strong> à partir des données
        stockées et le compare au hash enregistré. Si un seul caractère a été modifié,
        le hash recalculé sera totalement différent — la fraude est immédiatement détectée.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔐  Lancer la validation cryptographique complète", use_container_width=True):
        valide2, details = bc.verifier_chaine()

        if valide2:
            st.markdown("""
            <div class="banner-ok">
                <div class="b-icon">🏆</div>
                <div>
                    <div class="b-title">Chaîne parfaitement intègre</div>
                    <div class="b-sub">Tous les blocs sont authentiques — aucune modification détectée.</div>
                </div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="banner-err">
                <div class="b-icon">🚨</div>
                <div>
                    <div class="b-title">Alerte — Chaîne compromise !</div>
                    <div class="b-sub">Des modifications non autorisées ont été détectées.</div>
                </div>
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="sec-title">🔎 Résultat bloc par bloc</div>', unsafe_allow_html=True)

        # Bloc genesis
        g = bc.chaine[0]
        st.markdown(f"""
        <div class="step-check step-ok">
            <span style="font-size:1rem">🌱</span>
            <span><strong>Bloc #0 (Genesis)</strong> — Valide ✅</span>
            <span style="margin-left:auto;font-family:'DM Mono',monospace;font-size:0.68rem;color:#86efac">
                {g.hash[:20]}…
            </span>
        </div>
        """, unsafe_allow_html=True)

        for det in details:
            b   = bc.chaine[det["index"]]
            ok  = det["valid"]
            nom = b.donnees.get("etudiant", "—")
            txt = "Valide" if ok else "MODIFIÉ !"
            ico = "✅" if ok else "❌"

            st.markdown(f"""
            <div class="step-check {'step-ok' if ok else 'step-err'}">
                <span style="font-size:1rem">{ico}</span>
                <span><strong>Bloc #{det['index']}</strong> — 🎓 {nom} — {txt}</span>
                <span style="margin-left:auto;font-family:'DM Mono',monospace;font-size:0.68rem">
                    {b.hash[:20]}…
                </span>
            </div>
            """, unsafe_allow_html=True)

    # ── Zone pédagogique ───────────────────────────────────────
    st.markdown("---")
    st.markdown('<div class="sec-title">⚗️ Zone pédagogique — Simuler une falsification</div>', unsafe_allow_html=True)
    st.warning("⚠️ Cette zone démontre comment la blockchain détecte instantanément toute tentative de falsification.")

    if len(bc) > 1:
        idx = st.number_input(
            "Numéro du bloc à falsifier",
            min_value=1, max_value=len(bc)-1, value=1
        )
        if st.button("🔴  Simuler la falsification (démonstration pédagogique)", use_container_width=True):
            # Modifier les données SANS recalculer le hash → fraude détectable
            bc.chaine[idx].donnees["statut"] = "✅  Présent(e) ← [DONNÉES FALSIFIÉES]"
            st.markdown("""
            <div class="banner-err">
                <div class="b-icon">🚨</div>
                <div>
                    <div class="b-title">Fraude détectée instantanément !</div>
                    <div class="b-sub">
                        La modification a invalidé le hash SHA-256 du bloc.
                        C'est exactement pourquoi la blockchain est infalsifiable.
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)
            st.info("🔄 Appuyez sur F5 pour restaurer la chaîne depuis le fichier JSON.")
    else:
        st.info("ℹ️ Ajoutez d'abord des présences pour tester la détection de falsification.")
