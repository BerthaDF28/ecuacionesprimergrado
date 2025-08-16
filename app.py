import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de Primer Grado", layout="centered")

# Título de la app
st.title("🧮 Resuelve Ecuaciones de Primer Grado")

# Inicializar estado si es necesario
if 'a' not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)
    st.session_state.show_feedback = False
    st.session_state.correct = False

def generar_nueva_ecuacion():
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)
    st.session_state.show_feedback = False
    st.session_state.correct = False

def verificar_respuesta(respuesta_usuario):
    a = st.session_state.a
    b = st.session_state.b
    c = st.session_state.c
    try:
        respuesta_usuario = float(respuesta_usuario)
        x_correcto = (c - b) / a
        st.session_state.correct = abs(respuesta_usuario - x_correcto) < 1e-2
        st.session_state.show_feedback = True
    except:
        st.session_state.correct = False
        st.session_state.show_feedback = True

# Mostrar ecuación
a = st.session_state.a
b = st.session_state.b
c = st.session_state.c

ecuacion = f"{a}x"
if b < 0:
    ecuacion += f" - {abs(b)}"
else:
    ecuacion += f" + {b}"
ecuacion += f" = {c}"

st.latex(ecuacion)

# Input del usuario
respuesta_usuario = st.text_input("Ingresa el valor de x", "")

# Botón de verificación
if st.button("Verificar respuesta"):
    verificar_respuesta(respuesta_usuario)

# Mostrar feedback
if st.session_state.show_feedback:
    if st.session_state.correct:
        st.success("✅ ¡Correcto!")
    else:
        st.error("❌ Incorrecto. Intenta de nuevo.")

# Botón para nueva ecuación
if st.button("Generar nueva ecuación"):
    generar_nueva_ecuacion()
    st.experimental_rerun()
