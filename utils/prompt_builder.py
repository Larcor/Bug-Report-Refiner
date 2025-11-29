from config.constants import PromptConfig


class PromptBuilder:
    """Constructor de prompts."""
    
    @staticmethod
    def build_prompt(user_notes: str) -> str:
        """
        Construye un prompt completo para la generación de reportes de bugs.
        
        Args:
            user_notes (str): Notas del bug informales del usuario
            
        Returns:
            str: Prompt completo listo para el AI
            
        Raises:
            ValueError: Si user_notes está vacío
        """
        if not user_notes or not user_notes.strip():
            raise ValueError("Las notas del bug no pueden estar vacías")
        
        return f"{PromptConfig.SYSTEM_INSTRUCTION}\n\nAquí están las notas del bug:\n{user_notes}"
    
    @staticmethod
    def get_system_instruction() -> str:
        """
        Obtiene la plantilla de instrucciones del sistema.
        
        Returns:
            str: Instrucciones del sistema para el AI
        """
        return PromptConfig.SYSTEM_INSTRUCTION
