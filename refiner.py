"""
Bug Report Refiner - Main Entry Point
A Streamlit application that uses Google Gemini AI to transform informal bug notes
into professional bug reports following industry best practices.

Architecture:
- config/: Application configuration and constants
- services/: Business logic (Gemini AI integration)
- ui/: Streamlit UI components
- utils/: Utilities (validation, prompt building)
"""

from config.constants import MessageConfig
from services.gemini_service import GeminiService
from ui.components import UIComponents
from utils.prompt_builder import PromptBuilder
from utils.validators import InputValidator


def main():
    """Main application orchestration."""
    
    # Step 1: Configure page
    UIComponents.configure_page()
    
    # Step 2: Render UI components
    UIComponents.render_header()
    api_key = UIComponents.render_api_input()
    user_notes = UIComponents.render_notes_input()
    
    # Step 3: Handle user interaction
    if UIComponents.render_refine_button():
        # Step 4: Validate inputs
        is_valid, error_message = InputValidator.validate_all(api_key, user_notes)
        
        if not is_valid:
            UIComponents.show_error(error_message)
            return
        
        # Step 5: Generate report
        try:
            # Build prompt
            prompt = PromptBuilder.build_prompt(user_notes)
            
            # Initialize service and generate report
            gemini_service = GeminiService(api_key)
            
            with UIComponents.show_spinner():
                report = gemini_service.generate_bug_report(prompt)
            
            # Step 6: Display results
            UIComponents.render_report(report)
            
        except Exception as e:
            error_msg = MessageConfig.ERROR_API_FAILED.format(error=str(e))
            UIComponents.show_error(error_msg)
    
    # Render footer
    UIComponents.render_footer()


if __name__ == "__main__":
    main()

