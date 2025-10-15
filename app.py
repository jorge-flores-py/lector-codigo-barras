import streamlit as st
import numpy as np
import cv2
from pyzbar.pyzbar import decode

st.set_page_config(page_title="Lector de Código de Barras", page_icon="📷", layout="centered")

st.title("📷 Lector de Código de Barras")
st.write("Tocá el botón para abrir la cámara, escaneá el código y esperá que se muestre el número.")

# Estado
if "codigo_leido" not in st.session_state:
    st.session_state.codigo_leido = ""

# --- CÁMARA DESDE EL NAVEGADOR ---
if not st.session_state.codigo_leido:
    picture = st.camera_input("📸 Tomar foto del código")

    if picture:
        # Procesar imagen
        file_bytes = np.asarray(bytearray(picture.read()), dtype=np.uint8)
        img = cv2.imdecode(file_bytes, 1)

        # Detectar código de barras
        barcodes = decode(img)
        if not barcodes:
            st.warning("⚠️ No se detectó ningún código. Probá tomar otra foto con más luz.")
        else:
            for barcode in barcodes:
                barcode_data = barcode.data.decode("utf-8")
                st.session_state.codigo_leido = barcode_data
                st.success(f"✅ Código detectado: **{barcode_data}**")
else:
    st.text_input("📦 Código detectado:", st.session_state.codigo_leido)
    st.button("🔄 Escanear otro", on_click=lambda: st.session_state.update({"codigo_leido": ""}))
