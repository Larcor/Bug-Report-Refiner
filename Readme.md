# 🐞 Bug Report Refiner

**Aplicación web inteligente que transforma notas informales de bugs en reportes profesionales de calidad enterprise usando IA.**

Desarrollado con **Google Gemini AI** y **Streamlit**, este proyecto permite a QA testers y desarrolladores crear reportes de bugs estructurados y completos a partir de anotaciones rápidas e informales.

---

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Tecnologías](#-tecnologías)
- [Arquitectura del Proyecto](#-arquitectura-del-proyecto)
- [Instalación](#-instalación)
- [Configuración](#-configuración)
- [Uso](#-uso)
- [Cómo Funciona](#-cómo-funciona)
- [Análisis de Imágenes](#-análisis-de-imágenes)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Ejemplo de Uso](#-ejemplo-de-uso)

---

## ✨ Características

- 🤖 **IA Avanzada**: Utiliza Google Gemini 2.5 Flash para refinamiento inteligente
- 📸 **Análisis Visual**: Soporta capturas de pantalla para extraer contexto visual automáticamente
- 📝 **Formato Profesional**: Genera reportes siguiendo estándares de la industria
- 🎯 **Inferencia Inteligente**: Completa información faltante basándose en contexto textual y visual
- 🏗️ **Arquitectura Modular**: Código organizado siguiendo principios SOLID
- 🚀 **Fácil de Usar**: Interfaz web intuitiva con Streamlit
- ⚡ **Rápido y Eficiente**: Respuestas en segundos

---

## 🛠️ Tecnologías

### Core
- **Python 3.8+**: Lenguaje de programación principal
- **Streamlit**: Framework para la interfaz web interactiva
- **Google Generative AI (Gemini)**: Modelo de IA multimodal para generación de texto y análisis de imágenes
- **Pillow (PIL)**: Librería de procesamiento de imágenes para Python

### Arquitectura
- **Programación Orientada a Objetos**: Clases especializadas por responsabilidad
- **Principios SOLID**: Separación de concerns y diseño modular
- **Type Hints**: Tipado estático para mejor mantenibilidad

### Dependencias principales
```
streamlit>=1.28.0
google-generativeai>=0.3.0
Pillow>=10.0.0
```

---

## 🏛️ Arquitectura del Proyecto

El proyecto sigue una **arquitectura modular en capas**, separando responsabilidades en módulos especializados:

```
┌─────────────────────────────────────┐
│         refiner.py (Entry)          │ ← Orquestador principal
└─────────────────────────────────────┘
           │        │        │
    ┌──────┘        │        └──────┐
    ▼               ▼               ▼
┌────────┐    ┌──────────┐    ┌─────────┐
│   UI   │    │ Services │    │  Utils  │
│ Layer  │    │  Layer   │    │  Layer  │
└────────┘    └──────────┘    └─────────┘
    │               │               │
    └───────────────┼───────────────┘
                    ▼
            ┌──────────────┐
            │    Config    │
            │    Layer     │
            └──────────────┘
```

### Capas del Sistema

1. **Config Layer** (`config/`)
   - Configuración centralizada de la aplicación
   - Constantes y mensajes
   - Templates de prompts para IA

2. **Services Layer** (`services/`)
   - Lógica de negocio
   - Integración con Google Gemini API
   - Generación de reportes

3. **UI Layer** (`ui/`)
   - Componentes de interfaz Streamlit
   - Renderizado de elementos visuales
   - Gestión de interacciones del usuario

4. **Utils Layer** (`utils/`)
   - Validadores de entrada
   - Constructores de prompts
   - Funciones auxiliares

---

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/BugReportRefiner.git
cd BugReportRefiner/bugReportRefiner
```

### 2. Crear entorno virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install streamlit google-generativeai
```

O si tienes un archivo `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuración

### 1. Obtener API Key de Google Gemini

1. Ve a [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Create API Key"
4. Copia tu API key (guárdala de forma segura)

### 2. Configurar la aplicación

La API key se ingresa directamente en la interfaz web (sidebar) al ejecutar la aplicación. No necesitas configurar variables de entorno.

**Nota de Seguridad**: La API key NO se almacena, solo se usa durante la sesión actual.

---

## 🚀 Uso

### Ejecutar la aplicación

```bash
streamlit run refiner.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

### Flujo de uso

1. **Ingresa tu API Key** en el sidebar (campo de contraseña)
2. **Escribe tus notas del bug** en el área de texto principal
3. **[OPCIONAL] Adjunta una captura de pantalla** del error para proporcionar contexto visual
4. **Haz clic en "✨ Refinar Bug"**
5. **Espera unos segundos** mientras Gemini procesa tu solicitud (incluyendo el análisis de la imagen si la adjuntaste)
6. **Revisa el reporte generado** en formato markdown
7. **Copia el reporte** usando el expander "Ver código Markdown"

---

## 🔍 Cómo Funciona

### Flujo de Datos

```mermaid
sequenceDiagram
    participant Usuario
    participant UI as UI Components
    participant Validator as InputValidator
    participant Builder as PromptBuilder
    participant Service as GeminiService
    participant Gemini as Google Gemini AI

    Usuario->>UI: Ingresa notas del bug
    Usuario->>UI: [Opcional] Adjunta captura de pantalla
    Usuario->>UI: Hace clic en "Refinar Bug"
    UI->>Validator: Valida API key y notas
    
    alt Validación exitosa
        Validator-->>UI: Inputs válidos
        UI->>Builder: build_prompt(notas)
        Builder->>Builder: Combina system_instruction + notas
        Builder-->>UI: Prompt completo
        
        alt Con imagen adjunta
            UI->>UI: Agrega nota sobre imagen al prompt
            UI->>Service: generate_bug_report(prompt, image)
            Service->>Service: Procesa imagen con PIL
            Service->>Gemini: Envía prompt + imagen
        else Sin imagen
            UI->>Service: generate_bug_report(prompt)
            Service->>Gemini: Envía solo prompt
        end
        
        Gemini-->>Service: Reporte generado
        Service-->>UI: Retorna reporte
        UI->>Usuario: Muestra reporte formateado
    else Validación fallida
        Validator-->>UI: Error de validación
        UI->>Usuario: Muestra mensaje de error
    end
```

### Proceso Detallado

#### 1. **Entrada del Usuario**
El usuario proporciona:
- API Key de Google Gemini (sidebar)
- Notas informales del bug (área de texto)
- **[OPCIONAL]** Captura de pantalla del error (cargador de archivos)

#### 2. **Validación** (`utils/validators.py`)
```python
InputValidator.validate_all(api_key, user_notes)
```
- Verifica que la API key no esté vacía
- Verifica que las notas no estén vacías
- Retorna tupla `(bool, str)` con resultado y mensaje de error

#### 3. **Construcción del Prompt** (`utils/prompt_builder.py`)
```python
PromptBuilder.build_prompt(user_notes)
```
- Toma el `SYSTEM_INSTRUCTION` de `config/constants.py`
- Combina instrucciones del sistema con notas del usuario
- Retorna prompt completo listo para IA

**Ejemplo de prompt generado:**
```
### ROL
Actúa como un **Lead QA Automation Engineer**...

### TAREA
[Instrucciones detalladas]

### FORMATO DE SALIDA
[Estructura esperada del reporte]

---

### INPUT (Notas del Bug):
Aquí están las notas del bug:
El botón de login no funciona
```

#### 4. **Llamada a Gemini** (`services/gemini_service.py`)
```python
gemini_service = GeminiService(api_key)
report = gemini_service.generate_bug_report(prompt, image_file=uploaded_image)
```
- Configura la API de Gemini con la key proporcionada
- Usa el modelo `gemini-2.5-flash` con capacidad multimodal (texto + imagen)
- Procesa la imagen adjunta con PIL (Python Imaging Library) si se proporciona
- Envía el prompt completo junto con la imagen procesada
- Gemini analiza tanto el texto como la imagen para generar un reporte más completo
- Retorna el texto del reporte generado

#### 5. **Renderizado del Resultado** (`ui/components.py`)
```python
UIComponents.render_report(report)
```
- Muestra el reporte en formato Markdown
- Proporciona un expander con el código Markdown para copiar

---

## 📸 Análisis de Imágenes

### ¿Por qué usar imágenes?

La capacidad de adjuntar capturas de pantalla enriquece significativamente los reportes de bugs al proporcionar:

- **Contexto Visual Inmediato**: Gemini puede ver exactamente lo que vio el usuario
- **Detección Automática de Errores**: Extrae códigos de error, stack traces y mensajes visibles
- **Estado de UI**: Identifica botones deshabilitados, campos resaltados, elementos mal posicionados
- **Información Adicional**: Captura URLs, estados de sesión, datos mostrados en pantalla

### ¿Qué puede analizar Gemini en las imágenes?

El modelo Gemini 2.5 Flash tiene capacidades multimodales que le permiten:

1. **Leer texto en la imagen**: Extrae mensajes de error, códigos HTTP, stack traces
2. **Interpretar UI**: Identifica elementos visuales como botones, formularios, modales
3. **Detectar anomalías**: Encuentra elementos desalineados, overlapping, o elementos rotos
4. **Correlacionar con texto**: Combina lo que ve en la imagen con las notas textuales

### Formatos soportados

- PNG (`.png`)
- JPEG (`.jpg`, `.jpeg`)

### Ejemplo de uso con imagen

**Input (Texto + Imagen):**
```
Texto: "El botón de pago no responde"
Imagen: [Screenshot mostrando botón gris con cursor hover]
```

**Output mejorado:**
El reporte generado incluirá detalles adicionales extraídos de la imagen, como:
- "El botón 'Proceder al Pago' aparece visualmente deshabilitado (color gris #CCCCCC)"
- "Se observa un icono de carga infinita en el header"
- "La URL mostrada es /checkout?step=payment"

### Implementación técnica

```python
# En refiner.py
if uploaded_image:
    final_notes += "\n\n[SYSTEM NOTE: A screenshot has been attached...]"

# En gemini_service.py
if image_file:
    img = PIL.Image.open(image_file)
    content.append(img)
```

El sistema automáticamente:
1. Procesa la imagen con Pillow
2. La adjunta al prompt multimodal
3. Gemini analiza texto e imagen simultáneamente
4. Genera un reporte integrado con ambos contextos

---

## 📁 Estructura del Proyecto

```
bugReportRefiner/
│
├── config/                          # ⚙️ Configuración
│   ├── __init__.py                 # Exporta clases de config
│   └── constants.py                # Constantes de la app
│       ├── AppConfig               # Config de Streamlit
│       ├── MessageConfig           # Mensajes UI
│       └── PromptConfig            # Templates de prompts IA
│
├── services/                        # 🔧 Lógica de Negocio
│   ├── __init__.py                 # Exporta servicios
│   └── gemini_service.py           # Servicio de Gemini AI
│       └── GeminiService           # Clase principal del servicio
│
├── ui/                              # 🎨 Interfaz de Usuario
│   ├── __init__.py                 # Exporta componentes UI
│   └── components.py               # Componentes Streamlit
│       └── UIComponents            # Clase con métodos de UI
│
├── utils/                           # 🛠️ Utilidades
│   ├── __init__.py                 # Exporta utilidades
│   ├── prompt_builder.py           # Constructor de prompts
│   │   └── PromptBuilder           # Clase builder
│   └── validators.py               # Validadores
│       └── InputValidator          # Clase validadora
│
├── refiner.py                       # 🚀 Punto de entrada principal
├── .gitignore                       # Archivos ignorados por Git
├── Readme.md                        # Este archivo
└── venv/                            # Entorno virtual (ignorado)
```

### Descripción de Módulos

#### `config/constants.py`
Define tres clases de configuración:
- **AppConfig**: Configuración de página, modelo IA, settings UI
- **MessageConfig**: Todos los textos visibles al usuario
- **PromptConfig**: Template del system instruction para Gemini

#### `services/gemini_service.py`
**Clase `GeminiService`**:
- `__init__(api_key)`: Inicializa y configura Gemini
- `generate_bug_report(prompt, image_file=None)`: Genera el reporte (con soporte opcional de imagen)
- `is_configured()`: Verifica configuración

#### `ui/components.py`
**Clase `UIComponents`** (métodos estáticos):
- `configure_page()`: Configura página Streamlit
- `render_header()`: Renderiza cabecera
- `render_api_input()`: Input de API key
- `render_notes_input()`: Input de notas
- `render_image_uploader()`: Cargador de imágenes (PNG, JPG, JPEG)
- `render_refine_button()`: Botón de acción
- `render_report()`: Muestra reporte generado
- `show_error()` / `show_warning()` / `show_success()`: Mensajes
- `show_spinner()`: Indicador de carga
- `render_footer()`: Pie de página

#### `utils/prompt_builder.py`
**Clase `PromptBuilder`**:
- `build_prompt(user_notes)`: Construye prompt completo
- `get_system_instruction()`: Retorna template base

#### `utils/validators.py`
**Clase `InputValidator`**:
- `validate_api_key(api_key)`: Valida API key
- `validate_user_notes(notes)`: Valida notas
- `validate_all(api_key, notes)`: Valida todo

---

## 💡 Ejemplo de Uso

### Input (Notas informales)
```
el boton de pago no responde cuando tengo productos en descuento en el carrito
```

### Output (Reporte generado)

```markdown
**Title:** [BUG] Checkout - El botón de pago no responde cuando el carrito contiene productos en descuento

**Summary:**
Al intentar procesar el pago en el módulo de checkout con artículos en promoción activa en el carrito, 
el botón de pago se vuelve no interactivo, bloqueando la transacción y generando un impacto crítico
en la conversión de ventas.

**Preconditions (Inferidas):**
- Usuario autenticado en la plataforma
- Carrito de compras con al menos un producto con descuento/oferta aplicado
- Navegación exitosa hasta la página de checkout

**Steps to Reproduce:**
1. Iniciar sesión con credenciales válidas
2. Agregar al carrito un producto que tenga descuento/promoción activa
3. Navegar a la página de checkout
4. Completar información de envío (si aplica)
5. Hacer clic en el botón "Proceder al Pago" o equivalente

**Expected Result:**
El sistema debe procesar la acción del botón, llevando al usuario a la pasarela de pago o 
confirmación de orden sin importar si hay descuentos aplicados en los productos.

**Actual Result:**
El botón de pago no responde al clic. No se registra ninguna acción visual (cambio de estado, 
carga, redirección). El usuario queda bloqueado en la pantalla de checkout.

**Environment (Sugiere si no se especifica):**
No especificado - Asumido entorno Web General (Navegador moderno recomendado: Chrome/Edge últimas versiones)

**Severity Suggestion:**
Critical
*Justificación:* Este bug bloquea completamente el flujo de compra para usuarios con productos en 
descuento, afectando directamente los ingresos y la experiencia del cliente en un punto crítico del embudo de conversión.
```

---

## 🎯 Casos de Uso

Este proyecto es ideal para:

- ✅ **QA Testers**: Documentar bugs rápidamente durante sesiones de testing
- ✅ **Desarrolladores**: Crear reportes estructurados de bugs encontrados
- ✅ **Product Managers**: Obtener reportes profesionales de issues reportados por usuarios
- ✅ **Equipos Ágiles**: Acelerar la creación de tickets en Jira/Azure DevOps

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

---

## 👨‍💻 Autor

**Manuel**  
Proyecto de portafolio - Bug Report Refiner

---

## 🙏 Agradecimientos

- Google Gemini AI por proporcionar la tecnología de IA
- Streamlit por el framework de UI
- Comunidad de Python por las excelentes bibliotecas

---

**¿Preguntas o sugerencias?** Abre un issue en el repositorio.
