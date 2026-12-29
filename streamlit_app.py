import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta
import os

st.set_page_config(page_title="Daftari la Biashara", page_icon="🧮", layout="centered")
EAT = timezone(timedelta(hours=3))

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

FILE = "hifadhi_mauzo.csv"
if 'stoo' not in st.session_state:
    st.session_state.stoo = {
        "Sufuria": {"idadi": 20, "nunua": 10000, "uuza": 15000},
        "Laptop": {"idadi": 5, "nunua": 450000, "uuza": 550000},
        "Simu": {"idadi": 10, "nunua": 200000, "uuza": 260000},
        "Radio": {"idadi": 15, "nunua": 30000, "uuza": 45000}
    }
if 'sasa' not in st.session_state:
    st.session_state.sasa = []
if 'historia' not in st.session_state:
    st.session_state.historia = pd.read_csv(FILE).to_dict('records') if os.path.exists(FILE) else []
if 'onyesha_sajili' not in st.session_state:
    st.session_state.onyesha_sajili = False

def buluu(x):
    return f'<span class="btn-buluu" style="background:#0066CC;color:white !important;padding:3px 8px;border-radius:6px;font-weight:bold;">TZS {x:,.0f}</span>'

def nyekundu(x):
    return f'<span class="bidhaa-nyekundu" style="color:#D90429 !important;font-weight:bold;">{x}</span>'

# Nembo ya Mtengenezaji Juu Kabisa
st.markdown("""
<div style="text-align: center; margin-bottom: 10px;">
    <span class="designer-badge" style="background-color: #0066CC; color: white !important; padding: 6px 16px; border-radius: 20px; font-weight: bold; font-size: 14px; letter-spacing: 0.5px;">
        ✨ Paul MWASAMBAPA designer
    </span>
</div>
""", unsafe_allow_html=True)

st.title("🧮 Daftari Kamili la Biashara")

# Kitufe cha kufungua/kufunga sehemu ya Sajili Bidhaa
if st.button("📦 Sajili Bidhaa / Ongeza au Ondoa Stoo", use_container_width=True):
    st.session_state.onyesha_sajili = not st.session_state.onyesha_sajili

if st.session_state.onyesha_sajili:
    with st.container(border=True):
        t1, t2 = st.tabs(["➕ Ongeza Bidhaa", "🗑️ Ondoa Bidhaa"])
        with t1:
            c1, c2 = st.columns(2)
            jina = c1.text_input("Jina la Bidhaa:").strip().capitalize()
            qty = c1.number_input("Idadi Stoo:", min_value=1, value=10)
            b_nunua = c2.number_input("Bei Kununua:", min_value=0, step=500)
            b_uuza = c2.number_input("Bei Kuuzia:", min_value=0, step=500)
            if st.button("💾 Hifadhi Stoo", use_container_width=True):
                if jina and b_uuza > 0:
                    if jina in st.session_state.stoo:
                        st.session_state.stoo[jina]["idadi"] += qty
                        st.session_state.stoo[jina].update({"nunua": b_nunua, "uuza": b_uuza})
                    else:
                        st.session_state.stoo[jina] = {"idadi": qty, "nunua": b_nunua, "uuza": b_uuza}
                    st.session_state.onyesha_sajili = False
                    st.rerun()
        with t2:
            if st.session_state.stoo:
                futa_b = st.selectbox("Chagua Bidhaa ya Kuondoa:", list(st.session_state.stoo.keys()))
                if st.button("🗑️ Ondoa Bidhaa Kabisa", use_container_width=True):
                    del st.session_state.stoo[futa_b]
                    st.session_state.onyesha_sajili = False
                    st.rerun()

with st.container(border=True):
    st.subheader("📝 Rekodi Mauzo")
    if not st.session_state.stoo:
        st.warning("Sajili bidhaa hapo juu kwanza.")
    else:
        bidhaa = st.selectbox("Chagua Bidhaa:", list(st.session_state.stoo.keys()))
        info = st.session_state.stoo[bidhaa]
        mtaji = info.get('nunua', info.get('bei_kununua', 0))
        bei_elekezi = info.get('uuza', info.get('bei_kuuza', 0))
        st.caption(f"Stoo iliyopo: **{info.get('idadi', 0)} pcs** | Mtaji: TZS {mtaji:,.0f}")
        c1, c2 = st.columns(2)
        idadi = c1.number_input("Idadi:", min_value=1, value=1)
        bei = c2.number_input("Bei Kuuzia:", min_value=0, value=int(bei_elekezi), step=500)
        if st.button("➕ Jumlisha Bidhaa", use_container_width=True, type="primary"):
            if idadi > info.get("idadi", 0):
                st.error(f"Stoo haitoshi! Zimebaki {info.get('idadi', 0)} tu.")
            elif bei > 0:
                mauzo = idadi * bei
                faida = mauzo - (idadi * mtaji)
                muda = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
                st.session_state.stoo[bidhaa]["idadi"] -= idadi
                st.session_state.sasa.append({"Muda": muda, "Bidhaa": bidhaa, "Idadi": idadi, "Bei": bei, "Mauzo": mauzo, "Faida": faida})
                st.markdown(f"✅ {nyekundu(bidhaa)} ({idadi}) — {buluu(mauzo)}", unsafe_allow_html=True)

st.subheader("🟢 Mauzo ya Sasa")
if not st.session_state.sasa:
    st.info("Ubao ni mweupe (TZS 0).")
else:
    df = pd.DataFrame(st.session_state.sasa)
    muht = df.groupby("Bidhaa")[["Idadi", "Mauzo", "Faida"]].sum().reset_index()
    muht["Bidhaa"] = muht["Bidhaa"].apply(nyekundu)
    muht["Mauzo"] = muht["Mauzo"].apply(buluu)
    muht["Faida"] = muht["Faida"].apply(buluu)
    st.markdown(muht.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.markdown(f"<div style='margin:10px 0;padding:10px;border:3px solid #0066CC;border-radius:8px;font-weight:bold;'>BIDHAA: {df['Idadi'].sum()} | MAUZO: {buluu(df['Mauzo'].sum())} | FAIDA: {buluu(df['Faida'].sum())}</div>", unsafe_allow_html=True)
    if st.button("🔒 Funga Mahesabu ya Siku", use_container_width=True):
        muda = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
        maelezo = ", ".join([f"{r['Bidhaa']}({r['Idadi']})" for _, r in df.groupby("Bidhaa")["Idadi"].sum().reset_index().iterrows()])
        st.session_state.historia.append({"Tarehe": muda, "Bidhaa": maelezo, "Idadi": df['Idadi'].sum(), "Mauzo": df['Mauzo'].sum(), "Faida": df['Faida'].sum()})
        pd.DataFrame(st.session_state.historia).to_csv(FILE, index=False)
        st.session_state.sasa = []
        st.rerun()

with st.expander("🏪 Stoo Iliyobaki Dukani"):
    if st.session_state.stoo:
        stoo_df = pd.DataFrame([{"Bidhaa": nyekundu(k), "Stoo": v.get("idadi", 0), "Nunua": buluu(v.get("nunua", v.get("bei_kununua", 0))), "Uza": buluu(v.get("uuza", v.get("bei_kuuza", 0)))} for k, v in st.session_state.stoo.items()])
        st.markdown(stoo_df.to_html(escape=False, index=False), unsafe_allow_html=True)

if st.session_state.historia:
    st.subheader("📚 Kumbukumbu Zilizofungwa")
    df_h = pd.DataFrame(st.session_state.historia)
    df_hd = df_h.copy()
    df_hd["Mauzo"] = df_hd["Mauzo"].apply(buluu)
    df_hd["Faida"] = df_hd["Faida"].apply(buluu)
    st.markdown(df_hd.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.markdown(f"<div style='margin:10px 0;padding:10px;border:3px solid #0066CC;border-radius:8px;font-weight:bold;'>JUMLA MAUZO: {buluu(df_h['Mauzo'].sum())} | JUMLA FAIDA: {buluu(df_h['Faida'].sum())}</div>", unsafe_allow_html=True)
    st.download_button("📥 Pakua Excel (CSV)", df_h.to_csv(index=False).encode('utf-8'), "daftari.csv", "text/csv", use_container_width=True)

st.divider()
with st.expander("🧹 Futa Rekodi Zote na Kuanza Upya"):
    st.warning("⚠️ Hatua hii itafuta kumbukumbu zote za mauzo ya sasa na za siku zilizopita.")
    thibitisha = st.checkbox("Ndiyo, nina uhakika nataka kufuta rekodi zote.")
    if st.button("🗑️ Futa Kila Kitu Sasa", use_container_width=True):
        if thibitisha:
            st.session_state.sasa = []
            st.session_state.historia = []
            if os.path.exists(FILE):
                os.remove(FILE)
            st.rerun()
        else:
            st.error("Tafadhali weka tiki (✓) kwenye kisanduku cha kuthibitisha hapo juu kwanza.")

# --- MWISHO WA KODI ---
