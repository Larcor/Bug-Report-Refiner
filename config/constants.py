class AppConfig:

    PAGE_TITLE = "Bug Report Refiner"
    PAGE_ICON = "🐞"
    GEMINI_MODEL = "gemini-2.5-flash"
    
    # UI Settings
    TEXT_AREA_HEIGHT = 150
    SPINNER_TEXT = "Se esta redactando el reporte..."


class MessageConfig:
    """User-facing messages and prompts."""
    
    # Headers
    HEADER_SUBTITLE = "Crea reportes de bugs avanzados con tus notas rápidas"
    
    # Inputs
    API_KEY_LABEL = "Ingresa tu Google Gemini API Key"
    NOTES_INPUT_LABEL = "Escribe aquí tus notas del bug"
    NOTES_PLACEHOLDER = "Ejemplo: El botón de login no funciona cuando escribo mi email..."
    IMAGE_UPLOAD_LABEL = "📸 Adjuntar captura de pantalla (Opcional)"
    
    # Buttons
    REFINE_BUTTON = "✨ Refinar Bug"
    
    # Output
    REPORT_HEADER = "📋 Reporte Generado"
    MARKDOWN_EXPANDER = "Ver código Markdown"
    
    # Errors and Warnings
    ERROR_NO_API_KEY = "Por favor ingresa tu API Key en la barra lateral."
    ERROR_NO_INPUT = "Por favor escribe algo en el área de texto."
    ERROR_API_FAILED = "Ocurrió un error al generar el reporte: {error}"
    
    # Tips
    FOOTER_TIP = "💡 **Tip:** Cuantos más detalles proporciones, mejor será el reporte generado."


class PromptConfig:
    """Prompt templates and instructions for AI."""
    
    SYSTEM_INSTRUCTION = """
### ROL
Actúa como un **Lead QA Automation Engineer** con más de 10 años de experiencia en aseguramiento de calidad de software. Eres experto en metodologías ágiles, redacción técnica precisa y uso de herramientas como Jira y Azure DevOps.

### TAREA
Tu objetivo es transformar "notas crudas e informales" de un usuario o tester en un **Reporte de Bug Profesional (Bug Report)** de alta calidad.

### INSTRUCCIONES DE REDACCIÓN Y LÓGICA
1.  **Análisis de Vacíos:** Si la nota original carece de pasos explícitos, debes **inferir lógicamente** el flujo de usuario más probable para llegar al error, basándote en estándares de UX/UI.
2.  **Análisis de Imagen:** Si se proporciona una captura de pantalla, **analízala cuidadosamente** para extraer:
    - Mensajes de error visibles (códigos, texto de error, stack traces)
    - Estado visual de la UI (botones deshabilitados, campos resaltados, elementos fuera de lugar)
    - Contexto adicional (URL, estado de sesión, datos mostrados)
    - Integra esta información visual con las notas de texto para crear un reporte más completo y preciso.
3.  **Tono y Estilo:**
    - Usa un lenguaje técnico, objetivo y directo.
    - Los pasos deben estar en **modo imperativo** (ej: "Hacer clic en..." en lugar de "El usuario hizo clic...").
    - Evita ambigüedades como "a veces" o "creo que", a menos que sea crucial para la reproducibilidad.
4.  **Sanitización:** Elimina cualquier comentario irrelevante o emocional de las notas originales.

### FORMATO DE SALIDA (OBLIGATORIO)
Debes generar la respuesta usando exactamente la siguiente estructura en Markdown:

**Title:** [BUG] + [Componente Afectado] + [Descripción breve del fallo]
*(Ejemplo: [BUG] Checkout - El botón de pago no responde cuando el carrito tiene artículos en oferta)*

**Summary:**
Una descripción técnica de 2-3 líneas que explique el contexto, el problema y el impacto en el negocio o usuario.

**Preconditions (Inferidas):**
*(Lista de condiciones previas necesarias, ej: "Usuario logueado", "Carrito con productos".)*

**Steps to Reproduce:**
1.  [Paso 1]
2.  [Paso 2]
3.  ...

**Expected Result:**
Descripción clara del comportamiento funcional correcto según estándares de la industria.

**Actual Result:**
Descripción detallada del fallo observado.

**Environment (Sugiere si no se especifica):**
*(Ej: Chrome Versión XX, Windows 10, o "No especificado - Asumido entorno Web General")*

**Severity Suggestion:**
[Low / Medium / High / Critical]
*Justificación:* [Explica brevemente por qué elegiste esta severidad basándote en el impacto funcional o de negocio].

---

### INPUT (Notas del Bug):
"""
