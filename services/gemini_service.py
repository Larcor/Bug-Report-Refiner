import google.generativeai as genai
from typing import Optional

from config.constants import AppConfig


class GeminiService:
    """Configuración de Gemini"""
    
    def __init__(self, api_key: str):
        """
        Initialize the Gemini service.
        
        Args:
            api_key (str): Google Gemini API key
            
        Raises:
            ValueError: If api_key is empty or None
        """
        if not api_key:
            raise ValueError("API key cannot be empty")
        
        self._api_key = api_key
        self._model = None
        self._configure()
    
    def _configure(self) -> None:
        """Se configura Gemini con la API key"""
        genai.configure(api_key=self._api_key)
        self._model = genai.GenerativeModel(AppConfig.GEMINI_MODEL)
    
    def generate_bug_report(self, prompt: str) -> str:
        """
        Genera el reporte del bug
        
        Args:
            prompt (str): el prompt completo, incluyendo las notas del usuario (prompt final)
            
        Returns:
            str: Generated bug report text
            
        Raises:
            Exception: If generation fails
        """
        if not prompt:
            raise ValueError("Prompt cannot be empty")
        
        response = self._model.generate_content(prompt)
        return response.text
    
    def is_configured(self) -> bool:
        """
        Check if the service is properly configured.
        
        Returns:
            bool: True if service is configured and ready to use
        """
        return self._model is not None
