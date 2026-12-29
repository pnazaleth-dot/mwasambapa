import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta
import os, json

st.set_page_config(page_title="Daftari la Biashara", page_icon="🧮", layout="centered")
EAT = timezone(timedelta(hours=3))

NYWILA_ADMIN = "Mwasambapa2026"
NAMBA_YA_MALIPO = "07XX XXX XXX (Paul Mwasambapa)"
GHARAMA_LESENI = "TZS 10,000"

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

DB_USERS = "watumiaji_db.json"
def load_u():
    return json.load(open(DB_USERS)) if os.path.exists(DB_USERS) else dict()
def save_u(d):
    json.dump(d, open(DB_USERS, "w"))

if 'users' not in st.session_state: st.session_state.users = load_u()
if 'uid' not in st.session_state: st.session_state.uid = None
if 'adm' not in st.session_state: st.session_state.adm = False

def buluu(x): return f'<span class="btn-buluu" style="background:#0066CC;color:white !important;padding:3px 8px;border-radius:6px;font-weight:bold;">TZS {x:,.0f}</span>'
def nyekundu(x): return f'<span class="bidhaa-nyekundu" style="color:#D90429 !important;font-weight:bold;">{x}</span>'

st.markdown('<div style="text-align:center;margin-bottom:10px;"><span class="designer-badge" style="background:#0066CC;color:white !important;padding:6px 16px;border-radius:20px;font-weight:bold;font-size:14px;">✨ Paul MWASAMBAPA designer</span></div>', unsafe_allow_html=True)
st.title("🧮 Daftari Kamili la Biashara")

if st.session_state.uid is None and not st.session_state.adm:
    with st.container(border=True):
        st.subheader("🔐 Ingia Kwenye Daftari Lako")
        st.write("Weka namba yako ya simu (Unapata **majaribio 3 ya bure**).")
        namba = st.text_input("Namba ya Simu (mfano: 0712345678):").strip()
        if st.button("🚀 Ingia Kwenye Mfumo", use_container_width=True, type="primary"):
            if len(namba) >= 9 and namba.isdigit():
                if namba not in st.session_state.users:
                    st.session_state.users[namba] = {"majaribio": 0, "hali": "Bure", "tarehe": datetime.now(EAT).strftime("%Y-%m-%d")}
                    save_u(st.session_state.users)
                st.session_state.uid = namba
                st.rerun()
            else:
                st.error("⚠️ Weka namba sahihi ya simu.")
    with st.expander("👑 Sehemu ya Admin (Paul Mwasambapa)"):
        pw = st.text_input("Nywila ya Admin:", type="password")
        if st.button("🔓 Fungua Admin", use_container_width=True):
            if pw == NYWILA_ADMIN:
                st.session_state.adm = True
                st.rerun()
            else:
                st.error("❌ Nywila si sahihi!")
    st.stop()

if st.session_state.adm:
    st.subheader("👑 JOPO LA ADMIN")
    if st.button("🚪 Toka Admin", use_container_width=True):
        st.session_state.adm = False
        st.rerun()
    with st.container(border=True):
        mteja = st.text_input("Namba ya Simu ya Mteja:").strip()
        c1, c2 = st.columns(2)
        if c1.button("🌟 Ruhusu Mteja (VIP)", use_container_width=True, type="primary") and mteja:
            st.session_state.users[mteja] = {"majaribio": 0, "hali": "VIP", "tarehe": datetime.now(EAT).strftime("%Y-%m-%d")}
            save_u(st.session_state.users)
            st.success(f"✅ {mteja} ameruhusiwa!")
        if c2.button("🚫 Ondoa Mteja", use_container_width=True) and mteja in st.session_state.users:
            del st.session_state.users[mteja]
            save_u(st.session_state.users)
            st.warning(f"🗑️ {mteja} ameondolewa!")
    if st.session_state.users:
        df_u = pd.DataFrame([{"Simu": k, "Hali": v["hali"], "Majaribio": f"{v['majaribio']}/3", "Tarehe": v.get("tarehe", "-")} for k, v in st.session_state.users.items()])
        st.markdown(df_u.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.stop()

uid = st.session_state.uid
st.session_state.users = load_u()
if uid not in st.session_state.users:
    st.error("🚫 Akaunti yako imeondolewa na Admin.")
    if st.button("Rudi Mwanzo"):
        st.session_state.uid = None
        st.rerun()
    st.stop()

u_info = st.session_state.users[uid]
c_t1, c_t2 = st.columns((3, 1))
if u_info["hali"] == "VIP":
    c_t1.success(f"🌟 **{uid}** | **VIP (Leseni Kamili)**")
else:
    c_t1.warning(f"⏳ **{uid}** | Majaribio yaliyobaki: **{max(0, 3 - u_info['majaribio'])}/3**")
if c_t2.button("🚪 Toka", use_container_width=True):
    st.session_state.uid = None
    st.rerun()

if u_info["hali"] != "VIP" and u_info["majaribio"] >= 3:
    with st.container(border=True):
        st.error("🔒 MAJARIBIO 3 YA BURE YAMEKWISHA!")
        st.markdown(f"Lipia **{GHARAMA_LESENI}** kwenda **{NAMBA_YA_MALIPO}** kisha tuma namba yako (**{uid}**) WhatsApp uunganishwe.")
        if st.button("🔄 Nimeshalipia — Angalia Tena", use_container_width=True, type="primary"):
            st.rerun()
    st.stop()

FILE = f"hifadhi_{uid}.csv"
if 'stoo' not in st.session_state:
    st.session_state.stoo = {"Sufuria": {"idadi": 20.0, "kipimo": "pcs"}, "Laptop": {"idadi": 5.0, "kipimo": "pcs"}, "Simu": {"idadi": 10.0, "kipimo": "pcs"}, "Unga": {"idadi": 20.0, "kipimo": "Kg"}}
if 'sasa' not in st.session_state: st.session_state.sasa = list()
if 'historia' not in st.session_state: st.session_state.historia = pd.read_csv(FILE).to_dict('records') if os.path.exists(FILE) else list()
if 'hali_s' not in st.session_state: st.session_state.hali_s = None

cb1, cb2 = st.columns(2)
if cb1.button("➕ Sajili Bidhaa", use_container_width=True):
    st.session_state.hali_s = None if st.session_state.hali_s == "sajili" else "sajili"
if cb2.button("🗑️ Ondoa Bidhaa", use_container_width=True):
    st.session_state.hali_s = None if st.session_state.hali_s == "ondoa" else "ondoa"

if st.session_state.hali_s == "sajili":
    with st.container(border=True):
        jina = st.text_input("Jina la Bidhaa:").strip().capitalize()
        aina = st.radio("Aina:", ("Kawaida (pcs)", "Kipimo (Kg, Lita, n.k.)"))
        if "Kipimo" in aina:
            c1, c2 = st.columns(2)
            kip = c1.text_input("Kipimo:", value="Kg").strip()
            qty = c2.number_input("Idadi:", min_value=0.1, value=20.0, step=1.0)
        else:
            kip, qty = "pcs", float(st.number_input("Idadi (pcs):", min_value=1, value=10, step=1))
        if st.button("💾 Hifadhi Stoo", use_container_width=True, type="primary") and jina and kip:
            if jina in st.session_state.stoo:
                st.session_state.stoo[jina]["idadi"] += qty
                st.session_state.stoo[jina]["kipimo"] = kip
            else:
                st.session_state.stoo[jina] = {"idadi": qty, "kipimo": kip}
            st.session_state.hali_s = None
            st.rerun()

elif st.session_state.hali_s == "ondoa":
    with st.container(border=True):
        if st.session_state.stoo:
            fb = st.selectbox("Chagua ya Kuondoa:", list(st.session_state.stoo.keys()))
            if st.button("❌ Ondoa Kabisa", use_container_width=True):
                del st.session_state.stoo[fb]
                st.session_state.hali_s = None
                st.rerun()

with st.container(border=True):
    st.subheader("📝 Rekodi Mauzo")
    if st.session_state.stoo:
        bidhaa = st.selectbox("Chagua Bidhaa:", list(st.session_state.stoo.keys()))
        info = st.session_state.stoo[bidhaa]
        kip_s = info.get("kipimo", "pcs")
        baki_s = float(info.get("idadi", 0))
        c1, c2 = st.columns(2)
        idadi = float(c1.number_input("Idadi (pcs):", min_value=1, value=1)) if kip_s == "pcs" else c1.number_input(f"Kiasi ({kip_s}):", min_value=0.1, value=1.0, step=0.25)
        bei = c2.number_input(f"Bei ya 1 {kip_s} (TZS):", min_value=0, value=0, step=500)
        if bei > 0:
            st.markdown(f"Stoo: **{baki_s:g} {kip_s}** | Thamani Stoo Yote: {buluu(baki_s * bei)}", unsafe_allow_html=True)
        else:
            st.caption(f"Stoo: **{baki_s:g} {kip_s}**")
        if st.button("➕ Jumlisha Bidhaa", use_container_width=True, type="primary"):
            if idadi > baki_s:
                st.error(f"Stoo haitoshi! Zimebaki {baki_s:g} {kip_s}.")
            elif bei > 0:
                if u_info["hali"] != "VIP":
                    st.session_state.users[uid]["majaribio"] += 1
                    save_u(st.session_state.users)
                mauzo = idadi * bei
                st.session_state.stoo[bidhaa]["idadi"] -= idadi
                st.session_state.sasa.append({"Muda": datetime.now(EAT).strftime("%Y-%m-%d %H:%M"), "Bidhaa": bidhaa, "Kiasi": idadi, "Kipimo": kip_s, "Bei": bei, "Mauzo": mauzo})
                st.rerun()

st.subheader("🟢 Mauzo ya Sasa")
if not st.session_state.sasa:
    st.info("Ubao ni mweupe (TZS 0).")
else:
    df = pd.DataFrame(st.session_state.sasa)
    muht = df.groupby(("Bidhaa", "Kipimo"))(("Kiasi", "Mauzo")).sum().reset_index()
    muht["Kiasi Kilichouzwa"] = muht.apply(lambda r: f"{r['Kiasi']:g} {r['Kipimo']}", axis=1)
    md = muht[["Bidhaa", "Kiasi Kilichouzwa", "Mauzo"]].copy()
