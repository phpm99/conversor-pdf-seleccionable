import streamlit as st
import ocrmypdf
import tempfile
import os

st.set_page_config(page_title="Detector de Texto en PDF / OCR", page_icon="📄")
st.title("📄 Herramienta OCR: PDF Plano a Texto Seleccionable")
st.markdown("Subí tu archivo PDF plano y descarga una versión donde el texto pueda ser seleccionado y copiado.")

archivo_subido = st.file_uploader("Arrastra tu archivo PDF aquí", type=["pdf"])

if archivo_subido is not None:
    if st.button("Comenzar"):
        
        with st.spinner('Aplicando Inteligencia Óptica... Esto puede demorar un poco dependiendo de la cantidad de páginas.'):
            
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_entrada:
                temp_entrada.write(archivo_subido.read())
                ruta_entrada = temp_entrada.name
            
            ruta_salida = ruta_entrada.replace(".pdf", "_procesado.pdf")

            try:
                ocrmypdf.ocr(
                    ruta_entrada, 
                    ruta_salida, 
                    language='spa', 
                    force_ocr=True, 
                    deskew=True
                )
                
                with open(ruta_salida, "rb") as archivo_listo:
                    st.success("¡Documento procesado con éxito!")
                    st.download_button(
                        label="⬇️ Descargar PDF Seleccionable",
                        data=archivo_listo,
                        file_name=f"{archivo_subido.name.replace('.pdf', '')}_OCR.pdf",
                        mime="application/pdf"
                    )
            
            except Exception as e:
                st.error(f"Ocurrió un error técnico durante el escaneo: {e}")
                
            finally:
                # D. Limpieza: Borramos los archivos temporales para no saturar la memoria
                if os.path.exists(ruta_entrada):
                    os.remove(ruta_entrada)
                if os.path.exists(ruta_salida):
                    os.remove(ruta_salida)