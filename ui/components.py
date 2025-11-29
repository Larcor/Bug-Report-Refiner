import streamlit as st
from typing import Optional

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
    def render_refine_button() -> bool:
        """
        Renderiza el botón de refinamiento del bug.
        
        Returns:
            bool: True si el botón fue clicado
        """
        return st.button(MessageConfig.REFINE_BUTTON)
    
    @staticmethod
    def render_report(report_text: str) -> None:
        """
        Renderiza el reporte del bug generado.
        
        Args:
            report_text (str): Reporte del bug generado
        """
        st.subheader(MessageConfig.REPORT_HEADER)
        st.markdown(report_text)
        
        # Show markdown code block in an expander for easy copying
        with st.expander(MessageConfig.MARKDOWN_EXPANDER):
            st.code(report_text, language="markdown")
    
    @staticmethod
    def show_error(message: str) -> None:
        """
        Muestra un mensaje de error.
        
        Args:
            message (str): Mensaje de error a mostrar
        """
        st.error(message)
    
    @staticmethod
    def show_warning(message: str) -> None:
        """
        Muestra un mensaje de advertencia.
        
        Args:
            message (str): Mensaje de advertencia a mostrar
        """
        st.warning(message)
    
    @staticmethod
    def show_success(message: str) -> None:
        """
        Muestra un mensaje de éxito.
        
        Args:
            message (str): Mensaje de éxito a mostrar
        """
        st.success(message)
    
    @staticmethod
    def show_spinner(message: str = AppConfig.SPINNER_TEXT):
        """
        Muestra un spinner.
        
        Args:
            message (str): Mensaje a mostrar con el spinner
            
        Returns:
            Context manager for spinner
        """
        return st.spinner(message)
    
    @staticmethod
    def render_footer() -> None:
        """Renderiza el pie de página de la aplicación."""
        st.markdown("---")
        st.markdown(MessageConfig.FOOTER_TIP)
