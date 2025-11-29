from typing import Tuple

from config.constants import MessageConfig


class InputValidator:
    """Validador de entradas del usuario."""
    
    @staticmethod
    def validate_api_key(api_key: str) -> Tuple[bool, str]:
        """
        Valida la entrada de la API key.
        
        Args:
            api_key (str): API key a validar
            
        Returns:
            Tuple[bool, str]: (is_valid, error_message)
                - is_valid: True si la validación pasa
                - error_message: Mensaje de error si la validación falla, cadena vacía en caso contrario
        """
        if not api_key or not api_key.strip():
            return False, MessageConfig.ERROR_NO_API_KEY
        
        return True, ""
    
    @staticmethod
    def validate_user_notes(notes: str) -> Tuple[bool, str]:
        """
        Valida la entrada de las notas del usuario.
        
        Args:
            notes (str): Notas del usuario a validar
            
        Returns:
            Tuple[bool, str]: (is_valid, error_message)
                - is_valid: True si la validación pasa
                - error_message: Mensaje de error si la validación falla, cadena vacía en caso contrario
        """
        if not notes or not notes.strip():
            return False, MessageConfig.ERROR_NO_INPUT
        
        return True, ""
    
    @staticmethod
    def validate_all(api_key: str, notes: str) -> Tuple[bool, str]:
        """
        Valida todas las entradas al mismo tiempo.
        
        Args:
            api_key (str): API key a validar
            notes (str): Notas del usuario a validar
            
        Returns:
            Tuple[bool, str]: (is_valid, error_message)
                - is_valid: True si todas las validaciones pasan
                - error_message: First error message encountered, empty string if all valid
        """
        # Valida API key primero
        is_valid, error_msg = InputValidator.validate_api_key(api_key)
        if not is_valid:
            return False, error_msg
        
        # Luego valida notas
        return InputValidator.validate_user_notes(notes)
