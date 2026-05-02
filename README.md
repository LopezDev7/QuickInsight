# QuickInsight
Deja de perder tiempo en videos de 20 minutos; obtén la esencia en 10 segundos

QuickInsight es una herramienta de línea de comandos en Python que:
- Recibe un enlace (YouTube o artículo)
- Extrae el texto (YouTube: transcript; artículo: texto completo)
- Resume el contenido en 3 puntos clave y proporciona una conclusión accionable
- Muestra el resultado en una interfaz bonita de la terminal y/o lo guarda en un archivo de texto

Requisitos
- Python 3.8+ (recomendado)
- pip

Instalación
1) Clona este repositorio (u organiza los archivos)
2) Instala las dependencias:
   pip install -r requirements.txt
3) Copia el ejemplo de variables de entorno:
   cp .env.example .env
4) Obtén una API key para el sumario (ver sección API Key)

Uso
- Ejecuta:
  python quick_insight.py --url "<URL>" --format terminal --model groq
Opciones:
- --url: URL de YouTube o artículo
- --format: terminal | text | both
- --model: groq | gemini (configura SUMMARIZER_API_URL y SUMMARIZER_API_KEY en .env)
- --save / --output: guarda el resultado en un archivo

Notas
- El script escanea YouTube para transcripts o extrae texto de artículos, y luego resume usando una API externa si dispones de clave; si no, usa un fallback local.
- La salida se puede ver en la terminal o guardar en un archivo mediante --output.

Ejemplos
- Con salida en terminal:
  python quick_insight.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format terminal
- Guardar salida a archivo:
  python quick_insight.py --url "<URL>" --format text --output resumen.txt
