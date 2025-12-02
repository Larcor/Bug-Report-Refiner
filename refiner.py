from config.constants import MessageConfig
from services.gemini_service import GeminiService
from ui.components import UIComponents
from utils.prompt_builder import PromptBuilder
from utils.validators import InputValidator


def main():

    # Step 1: Configure page
    UIComponents.configure_page()
    
    # Step 2: Render UI components
    UIComponents.render_header()
    api_key = UIComponents.render_api_input()
    
    # Render inputs (Text + Image)
    user_notes = UIComponents.render_notes_input()
    uploaded_image = UIComponents.render_image_uploader()  # Capturamos la imagen
    
    # Step 3: Handle user interaction
    if UIComponents.render_refine_button():
        # Step 4: Valida inputs
        # Validamos lo básico (API Key y Notas de texto)
        is_valid, error_message = InputValidator.validate_all(api_key, user_notes)
        
        if not is_valid:
            UIComponents.show_error(error_message)
            return
        
        # Step 5: Generar reporte
        try:
            # Context Enhancement:
            # Si el usuario subió imagen, agregamos una nota explícita al texto
            final_notes = user_notes
            if uploaded_image:
                final_notes += "\n\n[SYSTEM NOTE: A screenshot has been attached. Please analyze the image for visual errors, error codes, or UI context and merge it with the user notes.]"

            # Build prompt
            prompt = PromptBuilder.build_prompt(final_notes)
            
            # Inicializa el serivio
            gemini_service = GeminiService(api_key)
            
            with UIComponents.show_spinner():
                # Genera el reporte
                report = gemini_service.generate_bug_report(
                    prompt=prompt, 
                    image_file=uploaded_image # Argumento opcional
                )
            
            # Step 6: Mostrar resultados
            UIComponents.render_report(report)
            
        except Exception as e:
            error_msg = MessageConfig.ERROR_API_FAILED.format(error=str(e))
            UIComponents.show_error(error_msg)
    
    # Render footer
    UIComponents.render_footer()


if __name__ == "__main__":
    main()