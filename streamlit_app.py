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

def buluu(x):
    return f'<span class="btn-buluu" style="background:#0066CC;color:white !important;padding:3px 8px;border-radius:6px;font-weight:bold;">TZS {x:,.0f}</span>'

def nyekundu(x):
    return f'<span class="bidhaa-nyekundu" style="color:#D90429 !important;font-weight:bold;">{x}</span>'

st.markdown("""
<div style="text-align: center; margin-bottom: 10px;">
    <span class="designer-badge" style="background-color: #0066CC; color: white !important; padding: 6px 16px; border-radius: 20px; font-weight: bold; font-size: 14px; letter-spacing: 0.5px;">
        ✨ Paul MWASAMBAPA designer
    </span>
</div>
""", unsafe_allow_html=True)

st.title("🧮 Daftari Kamili la Biashara")

# Vitufe viwili vikubwa pembeni kwa pembeni: Sajili Bidhaa & Ondoa Bidhaa
col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("➕ Sajili Bidhaa", use_container_width=True):
        st.session_state.hali_sajili = None if st.session_state.hali_sajili == "sajili" else "sajili"
with col_btn2:
    if st.button("🗑️ Ondoa Bidhaa", use_container_width=True):
        st.session_state.hali_sajili = None if st.session_state.hali_sajili == "ondoa" else "ondoa"

# Fomu ya Sajili Bidhaa
if st.session_state.hali_sajili == "sajili":
    with st.container(border=True):
        st.subheader("➕ Sajili / Ongeza Bidhaa Stoo")
        jina = st.text_input("Jina la Bidhaa (mfano: Simu, Unga, Sukari):").strip().capitalize()
        aina = st.radio("Aina ya Bidhaa:", ["Bidhaa ya Kawaida (Idadi / pcs)", "Bidhaa ya Kipimo (Kg, Lita, Mita, n.k.)"])
        
        if "Kipimo" in aina:
            c1, c2 = st.columns(2)
            kipimo = c1.text_input("Andika Kipimo (mfano: Kg, Lita, Mita):", value="Kg").strip()
            qty = c2.number_input(f"Idadi ya {kipimo} Zilizopo:", min_value=0.1, value=20.0, step=1.0)
        else:
            kipimo = "pcs"
            qty = float(st.number_input("Idadi Iliyopo (pcs):", min_value=1, value=10, step=1))

        if st.button("💾 Hifadhi Kwenye Stoo", use_container_width=True, type="primary"):
            if jina and kipimo:
                if jina in st.session_state.stoo:
                    st.session_state.stoo[jina]["idadi"] += qty
                    st.session_state.stoo[jina]["kipimo"] = kipimo
                else:
                    st.session_state.stoo[jina] = {"idadi": qty, "kipimo": kipimo}
                st.session_state.hali_sajili = None
                st.rerun()
            else:
                st.warning("⚠️ Tafadhali jaza jina la bidhaa na kipimo.")

# Fomu ya Ondoa Bidhaa
elif st.session_state.hali_sajili == "ondoa":
    with st.container(border=True):
        st.subheader("🗑️ Ondoa Bidhaa Kwenye Orodha")
        if st.session_state.stoo:
            futa_b = st.selectbox("Chagua Bidhaa ya Kuondoa:", list(st.session_state.stoo.keys()))
            if st.button("❌ Thibitisha Kuondoa Bidhaa Hii", use_container_width=True):
                del st.session_state.stoo[futa_b]
                st.session_state.hali_sajili = None
                st.rerun()
        else:
            st.info("Hakuna bidhaa iliyobaki kwenye stoo ya kufuta.")

with st.container(border=True):
    st.subheader("📝 Rekodi Mauzo")
    if not st.session_state.stoo:
        st.warning("Sajili bidhaa hapo juu kwanza.")
    else:
        bidhaa = st.selectbox("Chagua Bidhaa:", list(st.session_state.stoo.keys()))
        info = st.session_state.stoo[bidhaa]
        kipimo_sasa = info.get("kipimo", "pcs")
        stoo_baki = float(info.get("idadi", 0))
        
        c1, c2 = st.columns(2)
        if kipimo_sasa == "pcs":
            idadi = float(c1.number_input("Idadi Iliyouzwa (pcs):", min_value=1, value=1, step=1))
        else:
            idadi = c1.number_input(f"Kiasi Kilichouzwa ({kipimo_sasa}):", min_value=0.1, value=1.0, step=0.25)
            
        bei = c2.number_input(f"Bei ya 1 {kipimo_sasa} (TZS):", min_value=0, value=0, step=500)
        
        if bei > 0:
            thamani_stoo_yote = stoo_baki * bei
            st.markdown(f"Stoo iliyopo: **{stoo_baki:g} {kipimo_sasa}** &nbsp;|&nbsp; Jumla ya Pesa ya Stoo Yote ({stoo_baki:g} {kipimo_sasa}): {buluu(thamani_stoo_yote)}", unsafe_allow_html=True)
        else:
            st.caption(f"Stoo iliyopo: **{stoo_baki:g} {kipimo_sasa}** (Weka bei ya 1 {kipimo_sasa} kuona jumla ya pesa ya stoo yote)")
        
        if st.button("➕ Jumlisha Bidhaa", use_container_width=True, type="primary"):
            if idadi > stoo_baki:
                st.error(f"Stoo haitoshi! Zimebaki {stoo_baki:g} {kipimo_sasa} tu.")
            elif bei > 0:
                mauzo = idadi * bei
                muda = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
                st.session_state.stoo[bidhaa]["idadi"] -= idadi
                st.session_state.sasa.append({
                    "Muda": muda, 
                    "Bidhaa": bidhaa, 
                    "Kiasi": idadi, 
                    "Kipimo": kipimo_sasa,
                    "Bei": bei, 
                    "Mauzo": mauzo
                })
                st.markdown(f"✅ {nyekundu(bidhaa)} ({idadi:g} {kipimo_sasa}) — {buluu(mauzo)}", unsafe_allow_html=True)
            else:
                st.warning("⚠️ Tafadhali weka bei ya kuuzia.")

st.subheader("🟢 Mauzo ya Sasa")
if not st.session_state.sasa:
    st.info("Ubao ni mweupe (TZS 0).")
else:
    df = pd.DataFrame(st.session_state.sasa)
    muht = df.groupby(["Bidhaa", "Kipimo"])[["Kiasi", "Mauzo"]].sum().reset_index()
    muht["Kiasi Kilichouzwa"] = muht.apply(lambda r: f"{r['Kiasi']:g} {r['Kipimo']}", axis=1)
    muht_disp = muht[["Bidhaa", "Kiasi Kilichouzwa", "Mauzo"]].copy()
    muht_disp["Bidhaa"] = muht_disp["Bidhaa"].apply(nyekundu)
    muht_disp["Mauzo"] = muht_disp["Mauzo"].apply(buluu)
    st.markdown(muht_disp.to_html(escape=False, index=False), unsafe_allow_html=True)
    
    st.markdown(f"<div style='margin:10px 0;padding:10px;border:3px solid #0066CC;border-radius:8px;font-weight:bold;'>JUMLA KUU YA MAUZO: {buluu(df['Mauzo'].sum())}</div>", unsafe_allow_html=True)
    
    if st.button("🔒 Funga Mahesabu ya Siku", use_container_width=True):
        muda = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
        maelezo = ", ".join([f"{r['Bidhaa']}({r['Kiasi']:g} {r['Kipimo']})" for _, r in muht.iterrows()])
        st.session_state.historia.append({"Tarehe": muda, "Bidhaa Zilizouzwa": maelezo, "Mauzo": df['Mauzo'].sum()})
        pd.DataFrame(st.session_state.historia).to_csv(FILE, index=False)
        st.session_state.sasa = []
        st.rerun()

with st.expander("🏪 Stoo Iliyobaki Dukani"):
    if st.session_state.stoo:
        stoo_df = pd.DataFrame([
            {"Bidhaa": nyekundu(k), "Stoo Iliyobaki": f"{v.get('idadi', 0):g} {v.get('kipimo', 'pcs')}"} 
            for k, v in st.session_state.stoo.items()
        ])
        st.markdown(stoo_df.to_html(escape=False, index=False), unsafe_allow_html=True)

if st.session_state.historia:
    st.subheader("📚 Kumbukumbu Zilizofungwa")
    df_h = pd.DataFrame(st.session_state.historia)
    df_hd = df_h.copy()
    df_hd["Mauzo"] = df_hd["Mauzo"].apply(buluu)
    st.markdown(df_hd.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.markdown(f"<div style='margin:10px 0;padding:10px;border:3px solid #0066CC;border-radius:8px;font-weight:bold;'>JUMLA YA PESA ZOTE ZILIZOFUNGWA: {buluu(df_h['Mauzo'].sum())}</div>", unsafe_allow_html=True)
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
