import streamlit as st
import pandas as pd
from datetime import datetime, timezone, timedelta

# 1. Mpangilio wa ukurasa kwa ajili ya simu za mkononi
st.set_page_config(page_title="Daftari la Mauzo", page_icon="🧮", layout="centered")

# Kuweka saa za Tanzania (EAT - UTC+3)
EAT = timezone(timedelta(hours=3))

# 2. Kumbukumbu ya muda
if 'miamala_sasa' not in st.session_state:
    st.session_state.miamala_sasa = []
if 'kumbukumbu_zilizofungwa' not in st.session_state:
    st.session_state.kumbukumbu_zilizofungwa = []

# Mitindo ya rangi (Bidhaa Nyekundu & Pesa Kitufe cha Buluu)
def kitufe_buluu(kiasi):
    return f'<span style="background-color: #0066CC; color: white; padding: 4px 10px; border-radius: 6px; font-weight: bold; display: inline-block;">TZS {kiasi:,.0f}</span>'

def maandishi_mekundu(jina_bidhaa):
    return f'<span style="color: #D90429; font-weight: bold;">{jina_bidhaa}</span>'

st.title("🧮 Daftari la Mauzo ya Biashara")
st.caption("Rekodi mauzo, funga hesabu za siku, na pakua ripoti ya Excel kwenye simu yako.")

# 3. Sehemu ya kuingiza mauzo
with st.container(border=True):
    st.subheader("📝 Ingiza Mauzo Mapya")
    bidhaa = st.selectbox("Chagua Bidhaa:", ["Sufuria", "Laptop", "Simu", "Radio"])
    
    col1, col2 = st.columns(2)
    with col1:
        idadi = st.number_input("Idadi (pcs):", min_value=1, value=1, step=1)
    with col2:
        bei = st.number_input("Bei ya Moja (TZS):", min_value=0, step=1000)

    if st.button("➕ Jumlisha Mauzo", use_container_width=True, type="primary"):
        if idadi > 0 and bei > 0:
            jumla_mpya = idadi * bei
            tarehe_sasa = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
            
            st.session_state.miamala_sasa.append({
                "Tarehe na Muda": tarehe_sasa,
                "Bidhaa": bidhaa,
                "Idadi": idadi,
                "Bei ya Moja (TZS)": bei,
                "Jumla (TZS)": jumla_mpya
            })
            st.markdown(f"✅ Imehifadhiwa ({tarehe_sasa}): {maandishi_mekundu(bidhaa)} ({idadi} pcs) kwa {kitufe_buluu(jumla_mpya)}", unsafe_allow_html=True)
        else:
            st.warning("⚠️ Hakikisha Idadi na Bei zote ni kubwa kuliko 0.")

st.divider()

# 4. SEHEMU YA 1: MAUZO YA SASA (KABLA YA KUFUNGA)
st.subheader("🟢 Mauzo ya Sasa (Zamu/Siku Hii)")

if len(st.session_state.miamala_sasa) == 0:
    st.info("Ubao ni mweupe (TZS 0). Ingiza mauzo mapya hapo juu.")
else:
    df = pd.DataFrame(st.session_state.miamala_sasa)
    jumla_bidhaa = df['Idadi'].sum()
    jumla_pesa = df['Jumla (TZS)'].sum()

    st.write("**📊 Muhtasari kwa Kila Bidhaa:**")
    muhtasari = df.groupby("Bidhaa")[["Idadi", "Jumla (TZS)"]].sum().reset_index()
    muhtasari["Bidhaa"] = muhtasari["Bidhaa"].apply(maandishi_mekundu)
    muhtasari["Jumla (TZS)"] = muhtasari["Jumla (TZS)"].apply(kitufe_buluu)
    st.markdown(muhtasari.to_html(escape=False, index=False), unsafe_allow_html=True)

    st.markdown(f"""
        <div style="font-size: 16px; font-weight: bold; margin: 15px 0; padding: 12px; background-color: #F4F6F8; border-radius: 8px;">
            JUMLA YA BIDHAA: {jumla_bidhaa} pcs &nbsp;|&nbsp; 
            JUMLA KUU: <span style="background-color: #004C99; color: white; padding: 5px 12px; border-radius: 6px;">TZS {jumla_pesa:,.0f}</span>
        </div>
    """, unsafe_allow_html=True)

    with st.expander("📅 Tazama Orodha ya Miamala na Tarehe Zake"):
        df_display = df.copy()
        df_display["Bidhaa"] = df_display["Bidhaa"].apply(maandishi_mekundu)
        df_display["Bei ya Moja (TZS)"] = df_display["Bei ya Moja (TZS)"].apply(kitufe_buluu)
        df_display["Jumla (TZS)"] = df_display["Jumla (TZS)"].apply(kitufe_buluu)
        st.markdown(df_display.to_html(escape=False, index=False), unsafe_allow_html=True)

    if st.button("🔒 Funga Mahesabu ya Siku", use_container_width=True):
        muda_wa_kufunga = datetime.now(EAT).strftime("%Y-%m-%d %H:%M")
        
        st.session_state.kumbukumbu_zilizofungwa.append({
            "Tarehe ya Kufunga": muda_wa_kufunga,
            "Sufuria (pcs)": df[df["Bidhaa"] == "Sufuria"]["Idadi"].sum(),
            "Laptop (pcs)": df[df["Bidhaa"] == "Laptop"]["Idadi"].sum(),
            "Simu (pcs)": df[df["Bidhaa"] == "Simu"]["Idadi"].sum(),
            "Radio (pcs)": df[df["Bidhaa"] == "Radio"]["Idadi"].sum(),
            "Jumla Bidhaa": jumla_bidhaa,
            "Jumla ya Mauzo (TZS)": jumla_pesa
        })
        st.session_state.miamala_sasa = []
        st.rerun()

# 5. SEHEMU YA 2: KUMBUKUMBU ZA SIKU ZILIZOFUNGWA (HISTORY)
if len(st.session_state.kumbukumbu_zilizofungwa) > 0:
    st.divider()
    st.subheader("📚 Kumbukumbu za Siku Zilizofungwa")
    
    df_hist = pd.DataFrame(st.session_state.kumbukumbu_zilizofungwa)
    jumla_kuu_historia = df_hist["Jumla ya Mauzo (TZS)"].sum()
    
    df_hist_display = df_hist.copy()
    df_hist_display["Jumla ya Mauzo (TZS)"] = df_hist_display["Jumla ya Mauzo (TZS)"].apply(kitufe_buluu)
    df_hist_display = df_hist_display.rename(columns={
        "Sufuria (pcs)": maandishi_mekundu("Sufuria (pcs)"),
        "Laptop (pcs)": maandishi_mekundu("Laptop (pcs)"),
        "Simu (pcs)": maandishi_mekundu("Simu (pcs)"),
        "Radio (pcs)": maandishi_mekundu("Radio (pcs)")
    })
    
    st.markdown(df_hist_display.to_html(escape=False, index=False), unsafe_allow_html=True)
    st.markdown(f"<br>**JUMLA YA PESA ZOTE ZILIZOFUNGWA:** {kitufe_buluu(jumla_kuu_historia)}", unsafe_allow_html=True)
    
    csv = df_hist.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Pakua Ripoti Kuu (Excel / CSV)",
        data=csv,
        file_name=f"daftari_mauzo_{datetime.now(EAT).strftime('%Y-%m-%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )
