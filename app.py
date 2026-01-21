import streamlit as st
import pandas as pd

# Lógica de Validación Operativa
def analizar_riesgo(programado, real):
    """
    Evalúa el riesgo de una obra comparando el avance programado con el real.
    Esta función es el primer nivel de análisis en la mitigación de retrasos,
    permitiendo una clasificación inmediata del estado de la obra para
    disparar acciones correctivas basadas en umbrales predefinidos.
    """
    desvio = programado - real
    if desvio > 15: return "CRÍTICO", "Aplicar penalidad y reprogramar"
    if desvio > 5: return "RIESGO", "Aumentar supervisión en campo"
    return "OPTIMO", "Continuar según cronograma"

def generar_datos_obras():
    """
    Genera un DataFrame con datos simulados de 5 obras públicas.
    Incluye información sobre el presupuesto, avance programado vs. real,
    y coordenadas geográficas para cada obra.
    Estos datos son fundamentales para alimentar el dashboard y realizar
    análisis predictivos que ayuden a la mitigación de retrasos.
    """
    data = {
        'Obra': [
            'Puente El Sol', 'Hospital Central', 'Carretera Norte',
            'Escuela Bicentenario', 'Parque Metropolitano'
        ],
        'Presupuesto': [
            1200000, 2500000, 800000, 1500000, 950000
        ],
        'Avance Programado Mes 1': [10, 15, 12, 8, 10],
        'Avance Real Mes 1': [8, 14, 12, 7, 9],
        'Avance Programado Mes 2': [25, 30, 28, 22, 25],
        'Avance Real Mes 2': [20, 28, 25, 18, 22],
        'Avance Programado Mes 3': [40, 45, 42, 38, 40],
        'Avance Real Mes 3': [35, 42, 38, 33, 36],
        'lat': [19.4326, 19.4285, 19.4422, 19.4350, 19.4298],
        'lon': [-99.1332, -99.1399, -99.1276, -99.1410, -99.1350]
    }
    return pd.DataFrame(data)

def calcular_factor_riesgo(row):
    """
    Calcula el 'Factor de Riesgo de Incumplimiento' para una obra.
    Esta función es clave para la mitigación proactiva de retrasos, ya que
    identifica tendencias negativas en el avance. Si la brecha entre el
    avance programado y el real crece dos meses seguidos, se dispara una
    alerta predictiva para tomar acciones correctivas tempranas.
    """
    brecha_mes1 = row['Avance Programado Mes 1'] - row['Avance Real Mes 1']
    brecha_mes2 = row['Avance Programado Mes 2'] - row['Avance Real Mes 2']
    brecha_mes3 = row['Avance Programado Mes 3'] - row['Avance Real Mes 3']

    if brecha_mes3 > brecha_mes2 > brecha_mes1:
        return "Alerta Predictiva"
    return "Monitoreo Estándar"

def recomendar_accion(factor_riesgo):
    """
    Recomienda acciones de mitigación basadas en el factor de riesgo.
    """
    if factor_riesgo == "Alerta Predictiva":
        return "Revisión urgente de cronograma y recursos"
    return "Seguimiento regular"

st.set_page_config(layout="wide", page_title="SMIP: InfraGob - Panel de Control")
st.title("SMIP: InfraGob - Panel de Control")

# Generación y procesamiento de datos
df_obras = generar_datos_obras()
df_obras['Factor de Riesgo'] = df_obras.apply(calcular_factor_riesgo, axis=1)
df_obras['Accion de Mitigacion'] = df_obras['Factor de Riesgo'].apply(recomendar_accion)

# Dashboard
st.header("Monitor de Obras Públicas")
st.dataframe(df_obras)

st.header("Mapa de Obras")
st.map(df_obras)

st.header("Acciones de Mitigación Recomendadas")
acciones_criticas = df_obras[df_obras['Factor de Riesgo'] == 'Alerta Predictiva']
st.table(acciones_criticas[['Obra', 'Accion de Mitigacion']])
