import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta
import os

# 1. Mpangilio wa ukurasa kwa ajili ya simu za mkononi
st.set_page_config(page_title="Daftari Kamili la Biashara", page_icon="🧮", layout="centered")

# Kuweka saa za Tanzania (EAT - UTC+3)
EAT = timezone(timedelta(hours=3))

# 2. CSS Maalum: Kubadilisha kitufe cha "Jumlisha Bidhaa" kuwa KIJANI (Green)
st.markdown("""
    <style>
    div.stButton > button[kind="primary"] {
        background-color: #198754 !important;
        border-color: #198754 !important;
        color: white !important;
        font-weight: bold !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #157347 !important;
        border-color: #146c43 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Kumbukumbu ya muda & Hifadhi ya Faili (Persistence)
FAILI_KUMBUKUMBU = "hifadhi_ya_mauzo.csv"

if 'stoo' not in st.session_state:
    st.session_state.stoo = {
        "Sufuria": {"idadi": 20, "bei_kununua": 10000, "bei_kuuza": 15000},
        "Laptop": {"idadi": 5, "bei_kununua": 450000, "bei_kuuza": 550000},
        "Simu": {"idadi": 10, "bei_kununua": 200000, "bei_kuuza": 260000},
        "Radio": {"idadi": 15, "bei_kununua": 30000, "bei_kuuza": 45000}
    }

if 'miamala_sasa' not in st.session_state:
    st.session_state.miamala_sasa = []

if 'kumbukumbu_zilizofungwa' not in st.session_state:
    if os.path.exists(FAILI_KUMBUKUMBU):
        st.session_state.kumbukumbu_zilizofungwa = pd.read_csv(FAILI_KUMBUKUMBU).to_dict('records')
    else:
        st.session_state.kumbukumbu_zilizofungwa = []

# Mitindo ya rangi (Bidhaa Nyekundu & Pesa Kitufe cha Buluu)
def kitufe_buluu(kiasi):
    return f'<span style="background-color: #0066CC; color: white; padding: 4px 10px; border-radius: 6px; font-weight: bold; display: inline-block;">TZS {kiasi:,.0f}</span>'

def maandishi_mekundu(jina_bidhaa):
    return f'<span style="color: #D90429; font-weight: bold;">{jina_bidhaa}</span>'

st.title("🧮 Daftari Kamili la Biashara")
st.caption("Simamia stoo, andika bidhaa zako, kokotoa faida, na funga hesabu za siku.")

# 4. SEHEMU YA KUONGEZA BIDHAA MPYA AU KUJAZA STOO (Dynamic Inventory)
with st.expander("📦 Sajili Bidhaa Mpya / Ongeza Stoo Dukani"):
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        jina_jipya = st.text_input("Jina la Bidhaa (mfano: Mchele, Viatu):").strip().capitalize()
        idadi_mpya = st.number_input("Idadi Iliyopo Stoo:", min_value=1, value=10, step=1)
    with col_s2:
        kununua_mpya = st.number_input("Bei ya Kununulia (Moja - TZS):", min_value=0, step=500)
        kuuza_mpya = st.number_input("Bei ya Kuuzia (Moja - TZS):", min_value=0, step=500)
        
    if st.button("💾 Hifadhi Kwenye Stoo", use_container_width=True):
        if jina_jipya and kuuza_mpya > 0:
            if jina_jipya in st.session_state.stoo:
                st.session_state.stoo[jina_jipya]["idadi"] += idadi_mpya
                st.session_state.stoo[jina_jipya]["bei_kununua"] = kununua_mpya
                st.session_state.stoo[jina_jipya]["bei_kuuza"] = kuuza_mpya
                st.success(f"✅ Stoo ya {jina_jipya} imeongezwa! Jumla sasa: {st.session_state.stoo[jina_jipya]['idadi']} pcs")
            else:
                st.session_state.stoo[jina_jipya] = {
                    "idadi": idadi_mpya,
                    "bei_kununua": kununua_mpya,
                    "bei_kuuza": kuuza_mpya
                }
                st.success(f"✅ Bidhaa mpya '{jina_jipya}' imesajiliwa kwenye stoo!")
            st.rerun()
        else:
            st.warning("⚠️ Tafadhali jaza jina la bidhaa na bei ya kuuzia.")

# 5. SEHEMU YA KUINGIZA MAUZO (POS)
with st.container(border=True):
    st.subheader("📝 Rekodi Mauzo Mapya")
    
    orodha_bidhaa = list(st.session_state.stoo.keys())
    bidhaa = st.selectbox("Chagua Bidhaa:", orodha_bidhaa)
    
    info_bidhaa = st.session_state.stoo[bidhaa]
    stoo_iliyobaki = info_bidhaa["idadi"]
    
    if stoo_iliyobaki <= 3:
        st.warning(f"⚠️ Tahadhari ya Stoo: Zimebaki **{bidhaa} {stoo_iliyobaki} tu** dukani!")
    else:
        st.caption(f"Stoo iliyopo: **{stoo_iliyobaki} pcs** | Mtaji wa moja: TZS {info_bidhaa['bei_kununua']:,.0f}")

    col1, col2 = st.columns(2)
    with col1:
        idadi = st.number_input("Idadi Iliyouzwa:", min_value=1, value=1, step=1)
    with col2:
        bei_kuuza = st.number_input("Bei ya Kuuzia (Moja - TZS):", min_value=0, value=int(info_bidhaa["bei_kuuza"]), step=500)

    # KITUFE CHA KIJANI (Green Button)
    if st.button("➕ Jumlisha Bidhaa", use_container_width=True, type="primary"):
        if idadi > stoo_iliyobaki:
            st.error(f"❌ Stoo haitoshi! Zimebaki {bidhaa} {stoo_iliyobaki} pekee dukani.")
        elif idadi > 0 and bei_kuuza > 0:
            jumla_mauzo = idadi * bei_kuuza
            jumla_mtaji = idadi * info_bidhaa["bei_kununua"]
            faida = jumla_mauzo - jumla_mtaji
            tarehe_sasa = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
            
            st.session_state.stoo[bidhaa]["idadi"] -= idadi
            
            st.session_state.miamala_sasa.append({
                "Tarehe na Muda": tarehe_sasa,
                "Bidhaa": bidhaa,
                "Idadi": idadi,
                "Bei ya Moja (TZS)": bei_kuuza,
                "Jumla Mauzo (TZS)": jumla_mauzo,
                "Faida (TZS)": faida
            })
            st.markdown(f"✅ Imeuzwa ({tarehe_sasa}): {maandishi_mekundu(bidhaa)} ({idadi} pcs) — Mauzo: {kitufe_buluu(jumla_mauzo)} | Faida: {kitufe_buluu(faida)}", unsafe_allow_html=True)
        else:
            st.warning("⚠️ Hakikisha Idadi na Bei zote ni kubwa kuliko 0.")

st.divider()

# 6. SEHEMU YA 1: MAUZO YA SASA (KABLA YA KUFUNGA)
st.subheader("🟢 Mauzo ya Sasa (Zamu/Siku Hii)")

if len(st.session_state.miamala_sasa) == 0:
    st.info("Ubao ni mweupe (TZS 0). Ingiza mauzo mapya hapo juu.")
else:
    df = pd.DataFrame(st.session_state.miamala_sasa)
    jumla_bidhaa = df['Idadi'].sum()
    jumla_pesa = df['Jumla Mauzo (TZS)'].sum()
    jumla_faida = df['Faida (TZS)'].sum()

    st.write("**📊 Muhtasari kwa Kila Bidhaa:**")
    muhtasari = df.groupby("Bidhaa")[["Idadi", "Jumla Mauzo (TZS)", "Faida (TZS)"]].sum().reset_index()
    muhtasari["Bidhaa"] = muhtasari["Bidhaa"].apply(maandishi_mekundu)
    muhtasari["Jumla Mauzo (TZS)"] = muhtasari["Jumla Mauzo (TZS)"].apply(kitufe_buluu)
    muhtasari["Faida (TZS)"] = muhtasari["Faida (TZS)"].apply(kitufe_buluu)
    st.markdown(muhtasari.to_html(escape=False, index=False), unsafe_allow_html=True)

    st.markdown(f"""
        <div style="font-size: 15px; font-weight: bold; margin: 15px 0; padding: 12px; background-color: #F4F6F8; border-radius: 8px;">
            BIDHAA: {jumla_bidhaa} pcs &nbsp;|&nbsp; 
            MAUZO: {kitufe_buluu(jumla_pesa)} &nbsp;|&nbsp; 
            FAIDA: {kitufe_buluu(jumla_faida)}
        </div>
    """, unsafe_allow_html=True)

    with st.expander("📅 Tazama Orodha ya Miamala na Tarehe Zake"):
        df_display = df.copy()
        df_display["Bidhaa"] = df_display["Bidhaa"].apply(maandishi_mekundu)
        df_display["Bei ya Moja (TZS)"] = df_display["Bei ya Moja (TZS)"].apply(kitufe_buluu)
        df_display["Jumla Mauzo (TZS)"] = df_display["Jumla Mauzo (TZS)"].apply(kitufe_buluu)
        df_display["Faida (TZS)"] = df_display["Faida (TZS)"].apply(kitufe_buluu)
        st.markdown(df_display.to_html(escape=False, index=False), unsafe_allow_html=True)

    if st.button("🔒 Funga Mahesabu ya Siku", use_container_width=True):
        muda_wa_kufunga = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
        maelezo_bidhaa = ", ".join([f"{row['Bidhaa']} ({row['Idadi']})" for _, row in df.groupby("Bidhaa")["Idadi"].sum().reset_index().iterrows()])
        
        st.session_state.kumbukumbu_zilizofungwa.append({
            "Tarehe ya Kufunga": muda_wa_kufunga,
            "Bidhaa Zilizouzwa": maelezo_bidhaa,
            "Jumla Bidhaa": jumla_bidhaa,
            "Jumla ya Mauzo (TZS)": jumla_pesa,
            "Faida Halisi (TZS)": jumla_faida
        })
        
        pd.DataFrame(st.session_state.kumbukumbu_zilizofungwa).to_csv(FAILI_KUMBUKUMBU, index=False)
        st.session_state.miamala_sasa = []
        st.rerun()

# 7. SEHEMU YA 2: HALI YA STOO ILIYOPO DUKANI
with st.expander("🏪 Tazama Stoo Iliyobaki Dukani"):
    data_stoo = [
        {
            "Bidhaa": maandishi_mekundu(k),
            "Zilizobaki (pcs)": v["idadi"],
            "Bei Kununua": kitufe_buluu(v["bei_kununua"]),
            "Bei Kuuza": kitufe_buluu(v["bei_kuuza"])
        }
        for k, v in st.session_state.stoo.items()
    ]
    st.markdown(pd.DataFrame(data_stoo).to_html(escape=False, index=False), unsafe_allow_html=True)

# 8. SEHEMU YA 3: KUMBUKUMBU ZA SIKU ZILIZOFUNGWA (HISTORY)
if len(st.session_state.kumbukumbu_zilizofungwa) > 0:
    st.divider()
    st.subheader("📚 Kumbukumbu za Siku Zilizofungwa")
    
    df_hist = pd.DataFrame(st.session_state.kumbukumbu_zilizofungwa)
    jumla_kuu_historia = df_hist["Jumla ya Mauzo (TZS)"].sum()
    jumla_faida_historia = df_hist["Faida Halisi (TZS)"].sum()
    
    df_hist_display = df_hist.copy()
    df_hist_display["Jumla ya Mauzo (TZS)"] = df_hist_display["Jumla ya Mauzo (TZS)"].apply(kitufe_buluu)
    df_hist_display["Faida Halisi (TZS)"] = df_hist_display["Faida Halisi (TZS)"].apply(kitufe_buluu)
    
    st.markdown(df_hist_display.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.markdown(f"""
        <div style="margin-top: 12px; font-weight: bold;">
            JUMLA YA MAUZO YOTE: {kitufe_buluu(jumla_kuu_historia)} &nbsp;|&nbsp; 
            JUMLA YA FAIDA YOTE: {kitufe_buluu(jumla_faida_historia)}
        </div>
    """, unsafe_allow_html=True)
    
        csv = df_hist.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Pakua Ripoti Kuu (Excel / CSV)",
        data=csv,
        file_name=f"daftari_biashara_{datetime.now(EAT).strftime('%Y-%m-%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )

