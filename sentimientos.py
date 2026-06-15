import streamlit as st
import requests
from bs4 import BeautifulSoup
import random

def sentimientos():
    """
    Ejecuta la logica combinada de Web Scrapping para la extraccion de texto 
    y simulacion analitica de procesamiento de lenguaje natural (NLP) de opiniones.
    
    Esta función está expuesta explícitamente para ser detectada por el puente
    dinámico de tu menú lateral en inicio.py.
    """
    st.title("🕷️ Análisis de Sentimientos y Web Scrapping")
    st.markdown(
        """
        Esta herramienta extrae cadenas de texto e hilos de comentarios desde foros, wikis o blogs de 
        manga/anime mediante web scrapping, procesando la polaridad de las opiniones de los lectores.
        """
    )
    
    st.write("---")
    st.subheader("🌐 Configuración del Scraper de Reseñas")
    
    # Campo de entrada para la URL de extraccion
    url_input = st.text_input(
        "Ingresa la URL del sitio web a analizar:",
        placeholder="https://es.wikipedia.org/wiki/Manga"
    )
    
    opcion_extraccion = st.selectbox(
        "¿Qué elementos semánticos deseas extraer del HTML?",
        [
            "Bloques de texto narrativo / Párrafos (<p>)", 
            "Estructuras de títulos principales (<h1> a <h3>)", 
            "Comentarios analíticos completos"
        ]
    )
    
    if st.button("🚀 Iniciar Scrapping y Procesar Sentimientos"):
        if not url_input:
            st.warning("Por favor, digita una dirección URL válida para iniciar el proceso.")
        else:
            try:
                # Cabecera simulada para evitar bloqueos por seguridad de los servidores (Error 403)
                headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
                
                with st.spinner("Conectando con el servidor remoto y abstrayendo el DOM..."):
                    respuesta = requests.get(url_input, headers=headers, timeout=10)
                
                if respuesta.status_code == 200:
                    soup = BeautifulSoup(respuesta.text, 'html.parser')
                    textos_limpios = []
                    
                    # Filtramos las etiquetas HTML segun la solicitud del usuario
                    if "Párrafos" in opcion_extraccion:
                        elementos = soup.find_all('p')
                        textos_limpios = [el.text.strip() for el in elementos if el.text.strip()]
                    elif "títulos" in opcion_extraccion:
                        elementos = soup.find_all(['h1', 'h2', 'h3'])
                        textos_limpios = [f"[{el.name.upper()}] {el.text.strip()}" for el in elementos if el.text.strip()]
                    else:
                        # Si elige comentarios, extraemos parrafos simulando que son reviews individuales
                        elementos = soup.find_all('p')
                        textos_limpios = [el.text.strip() for el in elementos if len(el.text.strip()) > 30]
                    
                    if textos_limpios:
                        st.success(f"¡Extracción exitosa! Se localizaron {len(textos_limpios)} elementos de texto válidos.")
                        
                        # --- ANÁLISIS DE SENTIMIENTOS (NLP SIMULADO POR REGLAS SEMÁNTICAS) ---
                        st.write("---")
                        st.subheader("🧠 Reporte del Procesador de Sentimientos (NLP)")
                        
                        # Palabras clave para categorizar de forma automatica
                        palabras_positivas = ["bueno", "excelente", "obra", "arte", "mejor", "gran", "fantasía", "acción", "historia", "manga", "manhwa"]
                        palabras_negativas = ["malo", "peor", "aburrido", "ruina", "lento", "relleno", "pobre", "defecto", "problema"]
                        
                        conteo_pos = 0
                        conteo_neu = 0
                        conteo_neg = 0
                        
                        # Analizamos los primeros 10 parrafos/textos recuperados para no saturar la pantalla
                        muestras_analizables = textos_limpios[:10]
                        
                        for idx, texto in enumerate(muestras_analizables, 1):
                            texto_minuscula = texto.lower()
                            
                            # Evaluamos la presencia de palabras clave para determinar la polaridad
                            score_pos = sum(1 for p in palabras_positivas if p in texto_minuscula)
                            score_neg = sum(1 for p in palabras_negativas if p in texto_minuscula)
                            
                            if score_pos > score_neg:
                                sentimiento = "🟢 POSITIVO"
                                conteo_pos += 1
                            elif score_neg > score_pos:
                                sentimiento = "🔴 NEGATIVO"
                                conteo_neg += 1
                            else:
                                sentimiento = "🟡 NEUTRAL"
                                conteo_neu += 1
                                
                            # Mostramos cada review analizada de forma estetica
                            with st.expander(f"Texto extraído #{idx} - Polaridad: {sentimiento}"):
                                st.write(f'"{texto}"')
                                
                        # --- MÉTRICAS FINALES DE SENTIMIENTO ---
                        st.write("---")
                        st.subheader("📊 Balance General de Opiniones")
                        c1, c2, c3 = st.columns(3)
                        with c1:
                            st.metric(label="Opiniones Favorables", value=f"{conteo_pos}", delta="Fidelidad Alta")
                        with c2:
                            st.metric(label="Opiniones Neutrales", value=f"{conteo_neu}", delta="Estable", delta_color="off")
                        with c3:
                            st.metric(label="Opiniones Críticas", value=f"{conteo_neg}", delta="- Riesgo", delta_color="inverse")
                    else:
                        st.info("El scrapping se ejecuto correctamente, pero la página no contiene la estructura HTML seleccionada.")
                else:
                    st.error(f"No se pudo indexar el sitio. Código de respuesta del servidor: {respuesta.status_code}")
                    
            except requests.exceptions.MissingSchema:
                st.error("Protocolo ausente. Asegúrate de anteponer 'https://' o 'http://' en la dirección URL.")
            except Exception as e:
                st.error(f"Ocurrió una interrupción inesperada en el Scraper: {e}")

def main():
    """
    Función de respaldo para garantizar compatibilidad si el enrutador de inicio
    busca ejecutar el módulo invocando la función 'main'.
    """
    sentimientos()

# Compatibilidad operacional por si ejecutas el script de forma aislada en consola
if __name__ == "__main__":
    sentimientos()