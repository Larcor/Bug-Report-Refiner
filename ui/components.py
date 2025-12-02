import streamlit as st
from typing import Optional, Any  # <--- ESTA ES LA CLAVE: Agregamos 'Any' aquí

from config.constants import AppConfig, MessageConfig


class UIComponents:
    """Componentes UI de Streamlit"""
    
    @staticmethod
    def configure_page() -> None:
        """Configura la página de Streamlit"""
        st.set_page_config(
            page_title=AppConfig.PAGE_TITLE,
            page_icon=AppConfig.PAGE_ICON
        )
    
    @staticmethod
    def render_header() -> None:
        """Renderiza el encabezado de la aplicación"""
        st.title(f"{AppConfig.PAGE_ICON} {AppConfig.PAGE_TITLE}")
        st.markdown(MessageConfig.HEADER_SUBTITLE)
    
    @staticmethod
    def render_api_input() -> str:
        """
        Renderiza el campo de entrada de la API key en el sidebar.
        Returns:
            str: API key ingresada por el usuario
        """
        return st.sidebar.text_input(
            MessageConfig.API_KEY_LABEL,
            type="password"
        )
    
    @staticmethod
    def render_notes_input() -> str:
        """
        Renderiza el área de texto para las notas del bug.
        Returns:
            str: Notas del bug ingresadas por el usuario
        """
        return st.text_area(
            MessageConfig.NOTES_INPUT_LABEL,
            height=AppConfig.TEXT_AREA_HEIGHT,
            placeholder=MessageConfig.NOTES_PLACEHOLDER
        )

    @staticmethod
    def render_image_uploader() -> Optional[Any]:
        """
        Renderiza el cargador de imágenes.
        Returns:
            Optional[Any]: El archivo de imagen subido o None
        """
        return st.file_uploader(
            MessageConfig.IMAGE_UPLOAD_LABEL, 
            type=['png', 'jpg', 'jpeg'],
            help="Sube una captura del error para que la IA tenga más contexto."
        )
    
    @staticmethod
    def render_refine_button() -> bool:
        return st.button(MessageConfig.REFINE_BUTTON)
    
    @staticmethod
    def render_report(report_text: str) -> None:
        st.subheader(MessageConfig.REPORT_HEADER)
        st.markdown(report_text)
        with st.expander(MessageConfig.MARKDOWN_EXPANDER):
            st.code(report_text, language="markdown")
    
    @staticmethod
    def show_error(message: str) -> None:
        st.error(message)
    
    @staticmethod
    def show_warning(message: str) -> None:
        st.warning(message)
    
    @staticmethod
    def show_success(message: str) -> None:
        st.success(message)
    
    @staticmethod
    def show_spinner(message: str = AppConfig.SPINNER_TEXT):
        return st.spinner(message)
    
    @staticmethod
    def render_footer() -> None:
        st.markdown("---")
        st.markdown(MessageConfig.FOOTER_TIP)