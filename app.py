import streamlit as st
import cv2
from pyzbar.pyzbar import decode
import numpy as np

st.set_page_config(page_title="Lector de Código de Barras", page_icon="📷", layout="centered")

st.title("📷 Lector de Código de Barras")
st.write("Presioná el botón para activar la cámara, escaneá el código y esperá que se muestre el número.")

# Estado para guardar el código leído
if "codigo_leido" not in st.session_state:
    st.session_state.codigo_leido = ""

# --- FUNCIÓN DE ESCANEO ---
def escanear_codigo():
    cap = cv2.VideoCapture(0)
    stframe = st.empty()
    codigo_detectado = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        barcodes = decode(frame)
        for barcode in barcodes:
            (x, y, w, h) = barcode.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            codigo_detectado = barcode.data.decode("utf-8")
            cv2.putText(frame, codigo_detectado, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # Mostrar cámara en pantalla
        stframe.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        # Si se detecta el código → corta el loop
        if codigo_detectado:
            st.session_state.codigo_leido = codigo_detectado
            break

    cap.release()
    stframe.empty()

# --- INTERFAZ PRINCIPAL ---
col1, col2 = st.columns(2)

with col1:
    if st.button("📸 Iniciar escaneo"):
        escanear_codigo()

with col2:
    if st.button("🔄 Limpiar campo"):
        st.session_state.codigo_leido = ""

# --- CAMPO PARA MOSTRAR EL RESULTADO ---
st.text_input("📦 Código detectado:", st.session_state.codigo_leido, key="campo_codigo")
