import streamlit as st
from pyzbar.pyzbar import decode
from PIL import Image
import numpy as np

st.set_page_config(page_title="Lector de Código de Barras", page_icon="📷", layout="centered")

st.title("📷 Lector de Código de Barras")
st.write("Presioná el botón para abrir la cámara y escanear el código.")

# Estado
if "codigo_leido" not in st.session_state:
    st.session_state.codigo_leido = ""

# --- CÁMARA DESDE NAVEGADOR ---
if not st.session_state.codigo_leido:
    picture = st.camera_input("📸 Tomar foto del código")

    if picture:
        img = Image.open(picture)
        img_np = np.array(img)

        # Detectar códigos
        barcodes = decode(img_np)
        if not barcodes:
            st.warning("⚠️ No se detectó ningún código. Probá tomar otra foto con más luz o enfoque.")
        else:
            for barcode in barcodes:
                codigo = barcode.data.decode("utf-8")
                st.session_state.codigo_leido = codigo
                st.success(f"✅ Código detectado: **{codigo}**")
else:
    st.text_input("📦 Código detectado:", st.session_state.codigo_leido)
    st.button("🔄 Escanear otro", on_click=lambda: st.session_state.update({"codigo_leido": ""}))
