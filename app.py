import streamlit as st
import pandas as pd

# Lógica de Validación Operativa
def analizar_riesgo(programado, real):
    desvio = programado - real
    if desvio > 15: return "CRÍTICO", "Aplicar penalidad y reprogramar"
    if desvio > 5: return "RIESGO", "Aumentar supervisión en campo"
    return "OPTIMO", "Continuar según cronograma"

st.title("SMIP: InfraGob - Panel de Control")
# Aquí Jules podrá agregar más funciones después