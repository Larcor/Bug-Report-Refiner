import google.generativeai as genai
import PIL.Image
from typing import Optional, Any, List 

from config.constants import AppConfig


class GeminiService:
    """Configuración de Gemini"""
    
    def __init__(self, api_key: str):
        """
        Inicializa el servicio de Gemini
        
        Args:
            api_key (str): API Key de Gemini
            
        Raises:
            ValueError: Si api_key es vacío o No
        """
        if not api_key:
            raise ValueError("API key no puede ser vacía")
        
        self._api_key = api_key
        self._model = None
        self._configure()
    
    def _configure(self) -> None:
        """Se configura Gemini con la API key"""
        genai.configure(api_key=self._api_key)
        self._model = genai.GenerativeModel(AppConfig.GEMINI_MODEL)
    
    def generate_bug_report(self, prompt: str, image_file: Optional[Any] = None) -> str:
        """
        Genera el reporte del bug, opcionalmente usando una imagen.
        
        Args:
            prompt (str): el prompt completo, incluyendo las notas del usuario.
            image_file (Optional[Any]): Archivo de imagen (bytes/UploadedFile).
            
        Returns:
            str: Texto del reporte del bug generado
            
        Raises:
            Exception: Si la generación falla
        """
        if not prompt:
            raise ValueError("Prompt no puede ser vacío")
        
        # Preparamos el contenido para la API
        content: List[Any] = [prompt]
        
        # Si hay imagen, la procesamos con Pillow y la agregamos a la lista
        if image_file:
            try:
                img = PIL.Image.open(image_file)
                content.append(img)
            except Exception as e:
                print(f"Error procesando imagen: {e}")
                # Continuamos aunque falle la imagen, solo con texto
                pass

        response = self._model.generate_content(content)
        return response.text
    
    def is_configured(self) -> bool:
        """
        Verifica si el servicio está correctamente configurado.
        
        Returns:
            bool: True si el servicio está configurado y listo para usar
        """
        return self._model is not None