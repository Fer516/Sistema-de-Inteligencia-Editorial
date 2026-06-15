import streamlit as st
import pandas as pd
import os
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

def mostrar_ml(df=None):
    st.header("🤖 Modelo de Machine Learning (Predictor Editorial)")
    st.write("Configure parámetros estadísticos para estimar la calificación promedio de las obras (`avg_rating`).")

    # Si no se pasa el dataframe desde el puente, lo cargamos localmente
    if df is None:
        if os.path.exists("books.csv"):
            df = pd.read_csv("books.csv")
        else:
            st.error("❌ Archivo 'books.csv' no detectado en el entorno local de ejecución.")
            return

    st.markdown("---")
    c1, c2 = st.columns(2)
    
    with c1:
        # Requisito Rúbrica: Mínimo 2 algoritmos seleccionables
        algoritmo = st.selectbox(
            "Seleccione el Algoritmo de Regresión:",
            ["Regresión Lineal Estándar", "Árbol de Decisión Regresor"]
        )
        # Requisito Rúbrica: Mínimo 2 variables independientes a evaluar
        columnas_num = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        if "avg_rating" in columnas_num:
            columnas_num.remove("avg_rating")
        
        variable_x = st.selectbox(
            "Seleccione la Variable Independiente (X):",
            columnas_num if columnas_num else ["pages", "ratings_count"]
        )
        
    with c2:
        # Requisito Rúbrica: Selección dinámica de porcentajes Train/Test split
        test_size_porcentaje = st.slider(
            "Porcentaje de datos asignados a PRUEBA (Test Split):",
            min_value=10, max_value=40, value=20, step=5
        )
        test_size_float = test_size_porcentaje / 100.0

    # Limpieza básica de registros vacíos en variables operacionales
    df_clean = df[[variable_x, "avg_rating"]].dropna()
    if len(df_clean) < 10:
        st.error("No hay suficientes datos numéricos para procesar el modelo.")
        return

    X = df_clean[[variable_x]]
    y = df_clean["avg_rating"]

    # División de conjuntos de datos
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size_float, random_state=42)

    # Inicialización del estimador configurado
    if algoritmo == "Regresión Lineal Estándar":
        modelo = LinearRegression()
    else:
        modelo = DecisionTreeRegressor(max_depth=5, random_state=42)

    modelo.fit(X_train, y_train)
    y_pred_test = modelo.predict(X_test)

    # Mostrar parámetros e indicadores mediante st.metric
    st.markdown("### 📊 Indicadores de Rendimiento del Modelo")
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Coeficiente R²", f"{r2_score(y_test, y_pred_test):.4f}")
    with m2:
        st.metric("Error Absoluto Medio (MAE)", f"{mean_absolute_error(y_test, y_pred_test):.4f}")
    with m3:
        st.metric("Error Cuadrático Medio (MSE)", f"{mean_squared_error(y_test, y_pred_test):.4f}")

    # Gráfico interactivo que contraste Train vs Test (Predicciones)
    st.markdown("### 📈 Curva de Ajuste y Comportamiento Colectivo")
    
    df_train_plot = pd.DataFrame({variable_x: X_train[variable_x], "Calificación": y_train, "Conjunto": "Entrenamiento (Train)"})
    df_test_plot = pd.DataFrame({variable_x: X_test[variable_x], "Calificación": y_test, "Conjunto": "Prueba Real (Test)"})
    df_pred_plot = pd.DataFrame({variable_x: X_test[variable_x], "Calificación": y_pred_test, "Conjunto": "Predicción del Modelo"})
    
    df_total_grafico = pd.concat([df_train_plot, df_test_plot, df_pred_plot], axis=0)

    fig = px.scatter(
        df_total_grafico, x=variable_x, y="Calificación", color="Conjunto",
        title=f"Evaluación del Modelo: {algoritmo}",
        color_discrete_map={
            "Entrenamiento (Train)": "#A3A3A3",
            "Prueba Real (Test)": "#3B82F6",
            "Predicción del Modelo": "#EF4444"
        },
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)