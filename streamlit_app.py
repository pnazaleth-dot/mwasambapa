import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta
import os
import json

st.set_page_config(page_title="Daftari la Biashara", page_icon="🧮", layout="centered")
EAT = timezone(timedelta(hours=3))

# ==========================================
# MIPANGILIO YAKO YA ADMIN (BADILISHA HAPA)
# ==========================================
NYWILA_ADMIN = "Mwasambapa2026"  # Badilisha iwe password yako ya siri
NAMBA_YA_MALIPO = "07XX XXX XXX (Paul Mwasambapa)"  # Weka namba yako ya simu/WhatsApp
GHARAMA_LESENI = "TZS 10,000"  # Weka bei unayotaka kuwatoza
# ==========================================

st.markdown("""
<style>
header[data-testid="stHeader"] {display: none !important;}
.block-container {border: 4px solid #0066CC !important; border-radius: 16px !important; padding: 20px !important; margin-top: 15px !important;}
html, body, [class*="css"], .stApp, p, label, h1, h2, h3, h4, th, td, span, div {color: #6A0DAD !important;}
button p, button span, button div, .btn-buluu, .designer-badge {color: white !important;}
.bidhaa-nyekundu {color: #D90429 !important; font-weight: bold !important;}
div.stButton > button[kind="primary"] {background-color: #198754 !important; border-color: #198754 !important; font-weight: bold !important;}
div.stButton > button[kind="secondary"], div.stDownloadButton > button {background-color: #7B3F00 !important; border-color: #7B3F00 !important; font-weight: bold !important;}
[data-testid="stVerticalBlockBorderWrapper"], div[data-testid="stExpander"] {border: 3px solid #0066CC !important; border-radius: 12px !important;}
table, th, td {border: 2px solid #0066CC !important; border-collapse: collapse !important;}
</style>
""", unsafe_allow_html=True)

FILE_WATUMIAJI = "watumiaji_db.json"

def pakia_watumiaji():
    if os.path.exists(FILE_WATUMIAJI):
        with open(FILE_WATUMIAJI, "r") as f:
            return json.load(f)
    return {}

def hifadhi_watumiaji(data):
    with open(FILE_WATUMIAJI, "w") as f:
        json.dump(data, f)

if 'watumiaji' not in st.session_state:
    st.session_state.watumiaji = pakia_watumiaji()
if 'mtumiaji_sasa' not in st.session_state:
    st.session_state.mtumiaji_sasa = None
if 'admin_mode' not in st.session_state:
    st.session_state.admin_mode = False

def buluu(x):
    return f'<span class="btn-buluu" style="background:#0066CC;color:white !important;padding:3px 8px;border-radius:6px;font-weight:bold;">TZS {x:,.0f}</span>'

def nyekundu(x):
    return f'<span class="bidhaa-nyekundu" style="color:#D90429 !important;font-weight:bold;">{x}</span>'

st.markdown("""
<div style="text-align: center; margin-bottom: 10px;">
    <span class="designer-badge" style="background-color: #0066CC; color: white !important; padding: 6px 16px; border-radius: 20px; font-weight: bold; font-size: 14px;">
        ✨ Paul MWASAMBAPA designer
    </span>
</div>
""", unsafe_allow_html=True)

st.title("🧮 Daftari Kamili la Biashara")

# ------------------------------------------
# SEHEMU YA 1: KUINGIA (LOGIN) KWA NAMBA YA SIMU
# ------------------------------------------
if st.session_state.mtumiaji_sasa is None and not st.session_state.admin_mode:
    with st.container(border=True):
        st.subheader("🔐 Ingia Kwenye Daftari Lako")
        st.write("Weka namba yako ya simu kuanza (Unapata **majaribio 3 ya bure**).")
        namba = st.text_input("Namba ya Simu (mfano: 0712345678):").strip()
        if st.button("🚀 Ingia Kwenye Mfumo", use_container_width=True, type="primary"):
            if len(namba) >= 9 and namba.isdigit():
                if namba not in st.session_state.watumiaji:
                    st.session_state.watumiaji[namba] = {"majaribio": 0, "hali": "Bure", "tarehe": datetime.now(EAT).strftime("%Y-%m-%d")}
                    hifadhi_watumiaji(st.session_state.watumiaji)
                st.session_state.mtumiaji_sasa = namba
                st.rerun()
            else:
                st.error("⚠️ Tafadhali weka namba sahihi ya simu (tarakimu 10).")

    with st.expander("👑 Sehemu ya Admin (Paul Mwasambapa Pekee)"):
        pass_ingiza = st.text_input("Weka Nywila ya Admin:", type="password")
        if st.button("🔓 Fungua Jopo la Admin", use_container_width=True):
            if pass_ingiza == NYWILA_ADMIN:
                st.session_state.admin_mode = True
                st.rerun()
            else:
                st.error("❌ Nywila si sahihi!")
    st.stop()

# ------------------------------------------
# SEHEMU YA 2: JOPO LA ADMIN (KUDHIBITI WATUMIAJI)
# ------------------------------------------
if st.session_state.admin_mode:
    st.subheader("👑 JOPO LA ADMIN (USIMAMIZI WA WATUMIAJI)")
    if st.button("🚪 Toka Kwenye Admin", use_container_width=True):
        st.session_state.admin_mode = False
        st.rerun()

    st.divider()
    with st.container(border=True):
        st.write("### ✅ Muunge Mteja Aliyelipia (VIP)")
        namba_mteja = st.text_input("Weka Namba ya Simu ya Mteja:").strip()
        col_a1, col_a2 = st.columns(2)
        with col_a1:
            if st.button("🌟 Ruhusu Mteja (Unlimited)", use_container_width=True, type="primary"):
                if namba_mteja:
                    st.session_state.watumiaji[namba_mteja] = {"majaribio": 0, "hali": "VIP (Amelipia)", "tarehe": datetime.now(EAT).strftime("%Y-%m-%d")}
                    hifadhi_watumiaji(st.session_state.watumiaji)
                    st.success(f"✅ Namba {namba_mteja} imeunganishwa kikamilifu!")
        with col_a2:
            if st.button("🚫 Funga / Ondoa Mteja", use_container_width=True):
                if namba_mteja in st.session_state.watumiaji:
                    del st.session_state.watumiaji[namba_mteja]
                    hifadhi_watumiaji(st.session_state.watumiaji)
                    st.warning(f"🗑️ Namba {namba_mteja} imeondolewa kwenye mfumo!")
                else:
                    st.error("Namba hiyo haipo kwenye orodha.")

    st.write("### 📋 Orodha ya Watumiaji Wote")
    if st.session_state.watumiaji:
        df_users = pd.DataFrame([
            {"Namba ya Simu": k, "Hali ya Akaunti": v["hali"], "Majaribio Aliyotumia": f"{v['majaribio']}/3", "Tarehe": v.get("tarehe", "-")}
            for k, v in st.session_state.watumiaji.items()
        ])
        st.markdown(df_users.to_html(escape=False, index=False), unsafe_allow_html=True)
    else:
        st.info("Bado hakuna mtumiaji aliyejisajili.")
    st.stop()

# ------------------------------------------
# SEHEMU YA 3: UKAGUZI WA LESENI YA MTUMIAJI
# ------------------------------------------
user_id = st.session_state.mtumiaji_sasa
st.session_state.watumiaji = pakia_watumiaji()

if user_id not in st.session_state.watumiaji:
    st.error("🚫 Akaunti yako imeondolewa na Admin. Tafadhali wasiliana na Paul Mwasambapa.")
    if st.button("Rudi Mwanzo"):
        st.session_state.mtumiaji_sasa = None
        st.rerun()
    st.stop()

user_info = st.session_state.watumiaji[user_id]
hali_user = user_info["hali"]
majaribio_yake = user_info["majaribio"]

# Upau wa juu wa taarifa za mtumiaji
c_top1, c_top2 = st.columns([3, 1])
with c_top1:
    if "VIP" in hali_user:
        st.success(f"🌟 Akaunti: **{user_id}** | Hali: **VIP (Leseni Kamili)**")
    else:
        baki = max(0, 3 - majaribio_yake)
        st.warning(f"⏳ Akaunti: **{user_id}** | Majaribio yaliyobaki: **{baki} kati ya 3**")
with c_top2:
    if st.button("🚪 Toka", use_container_width=True):
        st.session_state.mtumiaji_sasa = None
        st.rerun()

# KAMA AMEMALIZA MAJARIBIO 3 NA HAJALIPIA -> FUNGA MFUMO!
if "VIP" not in hali_user and majaribio_yake >= 3:
    with st.container(border=True):
        st.error("🔒 MUDA WAKO WA MAJARIBIO YA BURE (MARA 3) UMEKWISHA!")
        st.markdown(f"""
        Ili kuendelea kutumia **Daftari Kamili la Biashara** bila kikomo:
        1. Lipia ada ya leseni ya **{GHARAMA_LESENI}** kwenda namba: **{NAMBA_YA_MALIPO}**
        2. Tuma namba yako ya simu (**{user_id}**) WhatsApp kwenda namba hiyo ili uunganishwe papo hapo.
        """)
        if st.button("🔄 Nimeshalipia — Angalia Tena", use_container_width=True, type="primary"):
            st.rerun()
    st.stop()

# ------------------------------------------
# SEHEMU YA 4: DAFTARI KUU LA BIASHARA
# ------------------------------------------
FILE = f"hifadhi_{user_id}.csv"
if 'stoo' not in st.session_state:
    st.session_state.stoo = {
        "Sufuria": {"idadi": 20.0, "kipimo": "pcs"},
        "Laptop": {"idadi": 5.0, "kipimo": "pcs"},
        "Simu": {"idadi": 10.0, "kipimo": "pcs"},
        "Radio": {"idadi": 15.0, "kipimo": "pcs"},
        "Unga": {"idadi": 20.0, "kipimo": "Kg"}
    }
if 'sasa' not in st.session_state:
    st.session_state.sasa = []
if 'historia' not in st.session_state:
    st.session_state.historia = pd.read_csv(FILE).to_dict('records') if os.path.exists(FILE) else []
if 'hali_sajili' not in st.session_state:
    st.session_state.hali_sajili = None

col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("➕ Sajili Bidhaa", use_container_width=True):
        st.session_state.hali_sajili = None if st.session_state.hali_sajili == "sajili" else "sajili"
with col_btn2:
    if st.button("🗑️ Ondoa Bidhaa", use_container_width=True):
        st.session_state.hali_sajili = None if st.session_state.hali_sajili == "ondoa" else "ondoa"

if st.session_state.hali_sajili == "sajili":
    with st.container(border=True):
        st.subheader("➕ Sajili / Ongeza Bidhaa Stoo")
        jina = st.text_input("Jina la Bidhaa (mfano: Simu, Unga, Sukari):").strip().capitalize()
        aina = st.radio("Aina ya Bidhaa:", ["Bidhaa ya Kawaida (Idadi / pcs)", "Bidhaa ya Kipimo (Kg, Lita, Mita, n.k.)"])
        if "Kipimo" in aina:
            c1, c2 = st.columns(2)
            kipimo = c1.text_input("Andika Kipimo (mfano: Kg, Lita):", value="Kg").strip()
            qty = c2.number_input(f"Idadi ya {kipimo} Zilizopo:", min_value=0.1, value=20.0, step=1.0)
        else:
