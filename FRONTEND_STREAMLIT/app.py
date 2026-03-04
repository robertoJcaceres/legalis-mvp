import streamlit as st
import requests

# ==============================
# CONFIG
# ==============================

API_URL = "http://127.0.0.1:8000/ask"  # Cambiar cuando esté en Heroku

st.set_page_config(page_title="LEGALIS", layout="wide")

st.title("⚖️ LEGALIS")
st.caption("Asistente de jurisprudencia constitucional")

# ==============================
# SESSION STATE
# ==============================

if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ==============================
# INPUT
# ==============================

if pregunta := st.chat_input("Haz tu consulta jurídica..."):
    # Filtro simple para evitar saludos o consultas muy cortas
    if len(pregunta.strip().split()) < 3:
        with st.chat_message("assistant"):
            st.markdown(
                "LEGALIS está diseñado para responder **consultas jurídicas**. "
                "Por favor formula una pregunta legal más específica."
            )
        st.stop()

    st.session_state.messages.append({"role": "user", "content": pregunta})

    with st.chat_message("user"):
        st.markdown(pregunta)

    with st.spinner("Analizando jurisprudencia..."):

        response = requests.post(API_URL, json={"question": pregunta})

        if response.status_code == 200:
            data = response.json()
            answer = data["answer"]
            sources = data["sources"]
        else:
            st.error("Error al consultar la API")
            st.stop()

    # Formatear respuesta
    formatted = f"""
### I. Criterio jurisprudencial aplicable
{answer['criterio']}

### II. Fundamentación jurídica identificada en las sentencias
{answer['fundamentacion']}

### III. Conclusión clara y directa
{answer['conclusion']}
"""

    with st.chat_message("assistant"):
        st.markdown(formatted)

        st.markdown("### 📄 Sentencias relevantes")
        for source in sources:
            st.markdown(f"**Expediente:** {source['expediente']}")
            st.markdown(f"Score: {source['score']}")
            if source["url_pdf"]:
                st.link_button("📄 Abrir PDF", source["url_pdf"])
            st.markdown("---")

    st.session_state.messages.append({"role": "assistant", "content": formatted})