import streamlit as st
import qrcode
from datetime import datetime, timedelta
import pandas as pd
import io

# -------------------------------------------------
# SIDEOPSÆTNING
# -------------------------------------------------
st.set_page_config(
    page_title="Banedanmark – Arbejdstid",
    page_icon="⏱️",
    layout="wide"
)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("⏱️ Banedanmark – Arbejdstid (Prototype)")
st.caption("Arbejdstidsberegning, hviletidskontrol og QR-adgang")

st.divider()

# -------------------------------------------------
# TIDSINDTASTNING
# -------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    starttid = st.time_input(
        "Starttid",
        value=datetime.strptime("08:00", "%H:%M").time()
    )

with col2:
    sluttid = st.time_input(
        "Sluttid",
        value=datetime.strptime("16:00", "%H:%M").time()
    )

# -------------------------------------------------
# BEREGNING
# -------------------------------------------------
start_dt = datetime.combine(datetime.today(), starttid)
slut_dt = datetime.combine(datetime.today(), sluttid)

# Hvis vagten går over midnat
if slut_dt <= start_dt:
    slut_dt += timedelta(days=1)

arbejdstid_timer = (slut_dt - start_dt).seconds / 3600

st.success(f"🕒 Arbejdstid: **{arbejdstid_timer:.2f} timer**")

# -------------------------------------------------
# AI-LOGIK (REGLER + FORSLAG)
# -------------------------------------------------
if arbejdstid_timer > 8:
    forslag_slut = start_dt + timedelta(hours=8)
    st.warning(
        f"⚠️ Arbejdstiden overstiger 8 timer.\n\n"
        f"**AI-forslag:** Slut kl. {forslag_slut.time()}"
    )
else:
    st.info("✅ Arbejdstiden er inden for normal grænse")

# -------------------------------------------------
# HVILETID
# -------------------------------------------------
st.divider()

hviletid = st.number_input(
    "Timer siden sidste vagt",
    min_value=0.0,
    value=12.0,
    step=0.5
)

if hviletid < 11:
    st.error("❌ Hviletidsbrud (under 11 timer)")
else:
    st.success("✅ Ingen hviletidsbrud")

# -------------------------------------------------
# GRAF (UDEN MATPLOTLIB)
# -------------------------------------------------
st.divider()
st.subheader("📊 Arbejdstid – visualisering")

timer_df = pd.DataFrame({
    "Tidspunkt": ["Start", "Slut"],
    "Timer": [
        start_dt.hour + start_dt.minute / 60,
        slut_dt.hour + slut_dt.minute / 60
    ]
})

st.bar_chart(timer_df.set_index("Tidspunkt"))

# -------------------------------------------------
# QR-KODE (DELING AF APP)
# -------------------------------------------------
st.divider()
st.subheader("📱 QR-kode til app")

app_url = st.text_input(
    "Indsæt app-URL (fx Streamlit Cloud)",
    placeholder="https://din-app.streamlit.app"
)

if app_url:
    qr = qrcode.make(app_url)
    buffer = io.BytesIO()
    qr.save(buffer, format="PNG")

    st.image(
        buffer.getvalue(),
        caption="Scan for at åbne Banedanmark-appen",
        width=220
    )

st.divider()
st.caption("Prototype – Banedanmark • Streamlit")





