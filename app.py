import streamlit as st
from PIL import Image
import numpy as np
import pyzxing
import tempfile

st.set_page_config(page_title="Lector de Código de Barras", page_icon="📷", layout="centered")

st.title("📷 Lector de Código de Barras")
st.write("Tocá el botón para abrir la cámara, escaneá el código y esperá que se muestre el número.")

# Estado
if "codigo_leido" not in st.session_state:
    st.session_state.codigo_leido = ""

# --- Escaneo usando cámara del navegador ---
if not st.session_state.codigo_leido:
    picture = st.camera_input("📸 Tomar foto del código")

    if picture:
        # Guardar temporalmente la imagen
        img = Image.open(picture)
        temp_path = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
        img.save(temp_path.name)

        # Crear lector ZXing
        reader = pyzxing.BarCodeReader()
        result = reader.decode(temp_path.name)

        if result:
            codigo = result[0]['parsed']
            st.session_state.codigo_leido = codigo
            st.success(f"✅ Código detectado: **{codigo}**")
        else:
            st.warning("⚠️ No se detectó ningún código. Probá otra foto con mejor enfoque o luz.")
else:
    st.text_input("📦 Código detectado:", st.session_state.codigo_leido)
    st.button("🔄 Escanear otro", on_click=lambda: st.session_state.update({"codigo_leido": ""}))
