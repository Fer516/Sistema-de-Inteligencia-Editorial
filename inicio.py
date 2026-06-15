import streamlit as st
import pandas as pd
from PIL import Image
import os

st.set_page_config(
    page_title="Sistema de Inteligencia Editorial", 
    page_icon="📚", 
    layout="wide"
)

st.markdown("""
    <style>
    /* Fondo principal Negro Puro */
    .stApp {
        background-color: #000000 !important;
    }
    
    /* Textos principales en Blanco Puro y Gris Claro para contraste */
    h1, h2, h3, p, span, label, .stMarkdown {
        color: #FFFFFF !important;
    }
    
    /* Personalización de la barra lateral (Sidebar) en un Gris muy oscuro */
    [data-testid="stSidebar"] {
        background-color: #111111 !important;
        border-right: 1px solid #222222 !important;
    }
    [data-testid="stSidebar"] * {
        color: #E0E0E0 !important;
    }
    
    /* Estilizado de Selectbox y elementos interactivos */
    .stSelectbox div div {
        background-color: #1A1A1A !important;
        color: #FFFFFF !important;
        border-color: #333333 !important;
    }
    
    /* Enfoque o hover en elementos interactivos (borde verde/cyan sutil) */
    .stSelectbox div div:hover {
        border-color: #00FF66 !important;
    }
    
    /* Estilo de las líneas divisorias */
    hr {
        border-color: #222222 !important;
    }
    
    /* Ajuste de alertas de información */
    .stAlert {
        background-color: #1A1A1A !important;
        color: #FFFFFF !important;
        border: 1px solid #333333 !important;
    }
    </style>
""", unsafe_allow_html=True)

try:
    from exploratorio import eda
except ImportError:
    def eda(): st.error("No se encontró la función 'eda' dentro de 'exploratorio.py'")

def ejecutar_funcion_modulo(nombre_modulo, nombres_funciones):
    try:
        modulo = __import__(nombre_modulo)
        func = None
        for n in nombres_funciones:
            if hasattr(modulo, n):
                func = getattr(modulo, n)
                break
        if func:
            import inspect
            sig = inspect.signature(func)
            if 'df' in sig.parameters and os.path.exists("books.csv"):
                df_local = pd.read_csv("books.csv")
                func(df_local)
            else:
                func()
        else:
            st.warning(f"⚠️ Módulo `{nombre_modulo}.py` detectado, pero no se encontró una función principal ejecutable.")
    except Exception as e:
        st.error(f"Error al cargar el módulo `{nombre_modulo}`: {e}")

def main():
    st.sidebar.title("💻 Menú de Navegación")
    st.sidebar.markdown("---")
    
    menu = st.sidebar.selectbox(
        "Seleccione un Módulo:",
        [
            "🏠 INICIO", 
            "📊 ANALISIS EXPLORATORIO (EDA)", 
            "🤖 APRENDIZAJE AUTOMATICO (ML)", 
            "🎯 SISTEMA DE RECOMENDACION", 
            "🧠 INTERFAZ IA", 
            "🕷️ SCRAPING Y SENTIMIENTOS"
        ]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("📌 **Asignatura:** Ciencia de Datos\n\n⚙️ *Ingeniería en Sistemas y Redes Informáticas*")

    if menu == "🏠 INICIO":
        st.title("📚 SISTEMA DE INTELIGENCIA EDITORIAL & CIENCIA DE DATOS")
        st.subheader("Plataforma Avanzada de Análisis de Literatura, Mangas y Manhwas")
        st.markdown("---")
        
        st.markdown(
            """
            ### 🚀 Bienvenido al Sistema de Auditoría Digital
            Esta plataforma web integra herramientas avanzadas para evaluar el comportamiento del mercado editorial moderno, 
            estudiando tanto obras clásicas como formatos visuales analíticos (*Mangas y Manhwas*).
            
            #### 🛠️ Estructura del Ecosistema:
            - **Análisis Exploratorio Completo (EDA):** Auditoría analítica y métricas del archivo `books.csv`.
            - **Modelos de Aprendizaje Automático:** Entrenamiento predictivo dinámico con evaluación cruzada paramétrica.
            - **Motores de Recomendación y Raspado:** Procesamiento de similitudes algorítmicas y Web Scraping semántico.
            """
        )
        
        try:
            imagen_portada = Image.open("imagenPortada.jpeg")
            st.image(imagen_portada, use_container_width=True, caption="Análisis Inteligente de Catálogos Editoriales.")
        except FileNotFoundError:
            st.info("Alumna: Luisa Fernanda Medrano Cruz ")
            st.info("Codigo: SMSS037022 ")

    elif menu == "📊 ANALISIS EXPLORATORIO (EDA)":
        eda()

    elif menu == "🤖 APRENDIZAJE AUTOMATICO (ML)":
        ejecutar_funcion_modulo("ml", ["mostrar_ml", "ml", "main", "run"])

    elif menu == "🎯 SISTEMA DE RECOMENDACION":
        ejecutar_funcion_modulo("recomendacion", ["mostrar_recomendador", "main", "recomendacion", "run"])

    elif menu == "🧠 INTERFAZ IA":
        ejecutar_funcion_modulo("interfaz_ia", ["interfaz_ia", "main", "ia", "run"])

    elif menu == "🕷️ SCRAPING Y SENTIMIENTOS":
        ejecutar_funcion_modulo("sentimientos", ["sentimientos", "main", "scraping", "run"])

if __name__ == "__main__":
    main()