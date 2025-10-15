import streamlit as st
import cv2
from pyzbar.pyzbar import decode
import numpy as np

st.set_page_config(page_title="Lector de Código de Barras", page_icon="📷", layout="centered")

st.title("📷 Lector de Códigos de Barra")
st.write("Tocá el botón para activar la cámara, escaneá el código y esperá que se detecte...")

# Estado para guardar el valor leído
if "codigo_leido" not in st.session_state:
    st.session_state.codigo_leido = None

# Mostrar la cámara si no hay código leído
if st.session_state.codigo_leido is None:
    picture = st.camera_input("Tomar foto del código")
    
    if picture:
        # Convertir la imagen a formato OpenCV
        file_bytes = np.asarray(bytearray(picture.read()), dtype=np.uint8)
        img = cv2.imdecode(file_bytes, 1)

        # Buscar códigos de barra
        barcodes = decode(img)

        if not barcodes:
            st.warning("⚠️ No se detectó ningún código. Probá recortar o mejorar la luz.")
        else:
            for barcode in barcodes:
                barcode_data = barcode.data.decode("utf-8")
                st.session_state.codigo_leido = barcode_data
                st.success(f"✅ Código detectado: **{barcode_data}**")
                st.balloons()
else:
    # Mostrar el resultado y botón de copiar
    st.text_input("📦 Código escaneado:", st.session_state.codigo_leido)
    st.button("🔄 Escanear otro", on_click=lambda: st.session_state.update({"codigo_leido": None}))
