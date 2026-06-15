import streamlit as st
import pandas as pd

def mostrar_carga():
    """
    Implementa el modulo completo de Carga de Archivos externos
    permitiendo la exploracion interactiva de cualquier dataset CSV.
    """
    st.title("📂 Carga de Archivos y Análisis Dinámico")
    st.markdown(
        """
        Esta sección permite cargar archivos de datos externos (en formato `.csv`) para integrarlos 
        temporalmente al sistema. Úsalo para auditar inventarios adicionales, reportes de ventas o listas de usuarios.
        """
    )
    
    st.write("---")
    
    # Componente de subida de archivos (Uploader obligatorio)
    archivo_subido = st.file_uploader(
        "Selecciona un archivo CSV desde tu almacenamiento local:", 
        type=["csv"]
    )
    
    if archivo_subido is not None:
        try:
            # Leemos el archivo CSV subido de forma dinamica detectando comas o puntos y comas
            # Se usa un control preventivo por si el archivo viene delimitado de forma distinta
            try:
                df_usuario = pd.read_csv(archivo_subido, sep=',')
                if df_usuario.shape[1] <= 1:
                    archivo_subido.seek(0)
                    df_usuario = pd.read_csv(archivo_subido, sep=';')
            except:
                archivo_subido.seek(0)
                df_usuario = pd.read_csv(archivo_subido, sep=';')
                
            st.success("¡Archivo externo procesado y cargado con éxito!")
            
            # --- SECCIÓN DE METRICAS BÁSICAS (st.metric) ---
            st.subheader("📊 Resumen Estructural del Dataset Cargado")
            m1, m2, m3 = st.columns(3)
            
            with m1:
                st.metric(label="Total de Registros (Filas)", value=f"{df_usuario.shape[0]}")
            with m2:
                st.metric(label="Total de Atributos (Columnas)", value=f"{df_usuario.shape[1]}")
            with m3:
                st.metric(label="Celdas Vacías Detectadas (NaN)", value=f"{df_usuario.isna().sum().sum()}")
                
            # --- SECCIÓN DE VISUALIZACIÓN INTERACTIVA ---
            st.write("---")
            st.subheader("🔍 Vista Previa del Contenido")
            
            # Slider interactivo para controlar las filas a mostrar en pantalla
            max_filas = min(len(df_usuario), 100) # Limitamos el slider maximo a 100 por rendimiento
            if max_filas < 5:
                max_filas = 5
                
            filas_a_mostrar = st.slider(
                "Ajustar número de filas a visualizar simultáneamente:", 
                min_value=1, 
                max_value=max_filas, 
                value=min(10, len(df_usuario))
            )
            
            st.dataframe(df_usuario.head(filas_a_mostrar), use_container_width=True)
            
            # --- SECCIÓN DE ESTADÍSTICA DESCRIPTIVA AUTOMÁTICA ---
            st.write("---")
            if st.checkbox("⚙️ Activar Análisis Estadístico de Variables Cuantitativas"):
                st.subheader("📈 Propiedades Numéricas Descriptivas")
                columnas_numericas = df_usuario.select_dtypes(include=['number'])
                
                if not columnas_numericas.empty:
                    st.dataframe(columnas_numericas.describe(), use_container_width=True)
                else:
                    st.warning("El archivo subido no contiene columnas numéricas mapeables para cálculos estadísticos.")
                    
        except Exception as e:
            st.error(f"Error crítico al intentar parsear el archivo: {e}")
    else:
        # Mensaje de espera estético
        st.info("💡 Esperando la carga de un archivo para iniciar la auditoría de datos...")