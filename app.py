import streamlit as st
import pandas as pd
import os

# Importamos el módulo modularizado de inicio
import inicio

def main():
    """
    Punto de entrada alternativo (app.py) optimizado para 
    redirigir el flujo hacia el ecosistema principal en inicio.py
    """
    # Intentamos cargar el dataset correcto de libros de forma global si el script lo requiere
    try:
        if os.path.exists("books.csv"):
            df = pd.read_csv("books.csv", sep=",")
        else:
            df = None
    except Exception as e:
        df = None

    # Resolvemos el AttributeError buscando la función principal real de inicio.py
    if hasattr(inicio, "main"):
        # Ejecuta la interfaz avanzada con el selector de los 6 módulos
        inicio.main()
    elif hasattr(inicio, "mostrar_inicio"):
        # Mecanismo de respaldo por si mantienes código antiguo en caché
        try:
            inicio.mostrar_inicio(df)
        except TypeError:
            inicio.mostrar_inicio()
    else:
        st.error("❌ No se encontró la función principal de enrutamiento en `inicio.py`.")
        st.info("Asegúrate de que tu archivo `inicio.py` contenga la función `def main():` o `def mostrar_inicio():`")

if __name__ == "__main__":
    main()