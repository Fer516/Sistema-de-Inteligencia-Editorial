import pandas as pd
import streamlit as st
import os

def cargar_datos():
    """
    Carga el dataset unificado de libros, mangas y manhwas.
    Usa el decorador de cache de Streamlit para evitar recargar el archivo en cada click.
    """
    ruta_csv = "books.csv"
    
    if not os.path.exists(ruta_csv):
        st.error(f"No se encontro el archivo base '{ruta_csv}'. Verifica tu directorio.")
        return None
        
    try:
        # Cargamos el archivo delimitado por comas de forma estandar
        df = pd.read_csv(ruta_csv)
        
        # Limpieza basica y conversion de tipos numeriales
        df['avg_rating'] = pd.to_numeric(df['avg_rating'], errors='coerce').fillna(4.0)
        df['ratings_count'] = pd.to_numeric(df['ratings_count'], errors='coerce').fillna(0).astype(int)
        df['publish_year'] = pd.to_numeric(df['publish_year'], errors='coerce').fillna(2000).astype(int)
        df['pages'] = pd.to_numeric(df['pages'], errors='coerce').fillna(200).astype(int)
        
        return df
    except Exception as e:
        st.error(f"Error al procesar data_loader.py: {e}")
        return None