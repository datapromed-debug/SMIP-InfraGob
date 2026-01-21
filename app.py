
import streamlit as st
import pandas as pd

# Lógica de Validación Operativa
def analizar_riesgo(programado, real):
    desvio = programado - real
    if desvio > 15: return "CRÍTICO", "Aplicar penalidad y reprogramar"
    if desvio > 5: return "RIESGO", "Aumentar supervisión en campo"
    return "OPTIMO", "Continuar según cronograma"

st.title("SMIP: InfraGob - Panel de Control")

# Entradas de usuario
programado = st.number_input("Progreso Programado (%)", min_value=0, max_value=100, value=50)
real = st.number_input("Progreso Real (%)", min_value=0, max_value=100, value=40)

# Inicializar historial en el estado de la sesión
if 'history' not in st.session_state:
    st.session_state.history = []

# Botón para analizar
if st.button("Analizar Riesgo"):
    estado, recomendacion = analizar_riesgo(programado, real)
    st.metric(label="Estado del Proyecto", value=estado)
    st.write(f"**Recomendación:** {recomendacion}")

    # Guardar en el historial
    st.session_state.history.append({'Programado': programado, 'Real': real, 'Estado': estado, 'Recomendacion': recomendacion})

# Mostrar historial y gráfico si hay datos
if st.session_state.history:
    st.subheader("Historial de Análisis")
    history_df = pd.DataFrame(st.session_state.history)
    st.dataframe(history_df)

    st.subheader("Tendencia del Progreso")
    # Usar solo las columnas de progreso para el gráfico
    progress_df = history_df[['Programado', 'Real']]
    st.line_chart(progress_df)
