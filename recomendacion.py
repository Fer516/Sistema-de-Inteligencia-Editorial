import streamlit as st
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def mostrar_recomendador(df):
    st.header("🎯 Sistema de Recomendación Temática")
    st.write("Selecciona una obra y nuestro motor de similitud vectorial de cosenos te sugerirá lecturas parecidas.")
    
    if df is None or df.empty:
        st.warning("⚠️ No hay datos cargados para realizar recomendaciones.")
        return

    df_reco = df.copy()
    columnas_disponibles = df_reco.columns.tolist()
    
    campos_texto = [col for col in ['title', 'author', 'genre', 'synopsis'] if col in columnas_disponibles]
    df_reco['sopa_contenido'] = df_reco[campos_texto].astype(str).agg(' '.join, axis=1)

    st.subheader("🔬 Elige un título de la colección:")
    titulos = df_reco['title'].dropna().unique().tolist()
    libro_seleccionado = st.selectbox("Buscar obra:", titulos)
    
    stop_words_es = [
        'el', 'la', 'los', 'les', 'las', 'un', 'una', 'unos', 'unas', 'y', 'e', 'o', 'u',
        'en', 'de', 'del', 'al', 'con', 'por', 'para', 'como', 'que', 'su', 'sus', 'es', 'son'
    ]
    
    try:
        tfidf = TfidfVectorizer(stop_words=stop_words_es)
        matriz_tfidf = tfidf.fit_transform(df_reco['sopa_contenido'])
        
        similitud_coseno = cosine_similarity(matriz_tfidf, matriz_tfidf)
        
        idx = df_reco[df_reco['title'] == libro_seleccionado].index[0]
        similitudes = list(enumerate(similitud_coseno[idx]))
        similitudes = sorted(similitudes, key=lambda x: x[1], reverse=True)
        
        indices_recommended = [i[0] for i in similitudes[1:4]]
        
        if indices_recommended:
            obras_recomendadas = df_reco.iloc[indices_recommended]
            st.markdown("### 📚 Títulos Recomendados Basados en tu Preferencia:")
            cols = st.columns(3)
            
            for i, (_, row) in enumerate(obras_recomendadas.iterrows()):
                with cols[i % 3]:
                    st.markdown(f"""
                    <div style="background-color: #2C3E50; padding: 15px; border-radius: 10px; border-left: 5px solid #8E44AD; margin-bottom: 10px; color: white;">
                        <h4 style="margin-top: 0; color: white !important;">📖 {row['title']}</h4>
                        <p style="color: #BDC3C7 !important;"><strong>Autor:</strong> {row.get('author', 'Anónimo')}</p>
                        <p style="color: #BDC3C7 !important;"><strong>Género:</strong> {row.get('genre', 'General')}</p>
                        <p style="color: #F1C40F !important;"><strong>Calificación:</strong> ⭐ {row.get('avg_rating', 'N/A')}</p>
                    </div>
                    """, unsafe_allow_html=True) # Corregido aquí también
        else:
            st.info("No se hallaron coincidencias vectoriales suficientes.")
            
    except Exception as e:
        st.error(f"❌ Error en el cálculo vectorial del recomendador: {e}")