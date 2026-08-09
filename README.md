# QuickInsight

Deja de perder tiempo en videos de 20 minutos; obtén la esencia en 10 segundos.

Herramienta CLI en Python que recibe un enlace (YouTube o artículo), extrae el contenido y te devuelve **3 puntos clave** y una **conclusión accionable**.

## Cómo funciona

1. Extrae el texto según el tipo de enlace:
   - **YouTube**: transcripción del video (`youtube_transcript_api`)
   - **Artículo**: texto completo (`newspaper3k`, con fallback a `BeautifulSoup`)
2. Resume usando una API externa (Groq o Gemini) si tienes la clave configurada; si no, usa un resumen local por extracción.
3. Muestra el resultado en la terminal con una interfaz bonita (`rich`) y/o lo guarda en un archivo.

## Requisitos

- Python 3.8+
- pip

## Instalación

```bash
git clone https://github.com/LopezDev7/QuickInsight.git
cd QuickInsight
pip install -r requirements.txt
cp .env.example .env   # y completa tus claves (opcional)
```

## Uso

```bash
python quick_insight.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

### Opciones

| Opción      | Descripción                                              | Valores                  |
|-------------|----------------------------------------------------------|--------------------------|
| `--url`     | URL del video de YouTube o artículo (obligatoria)        | —                        |
| `--format`  | Formato de salida                                        | `terminal`, `text`, `both` |
| `--model`   | Modelo para el resumen                                   | `groq`, `gemini`         |
| `--save`    | Guardar la salida en un archivo                          | —                        |
| `--output`  | Ruta del archivo de salida                               | —                        |

### Ejemplos

```bash
# Solo salida en terminal
python quick_insight.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format terminal

# Guardar en un archivo
python quick_insight.py --url "https://ejemplo.com/un-articulo" --format text --output resumen.txt
```

## Configuración (opcional)

Sin clave, QuickInsight usa un resumen local básico. Para usar Groq o Gemini, define en tu `.env`:

```env
SUMMARIZER_API_URL=https://tu-api.com/v1
SUMMARIZER_API_KEY=tu-clave
```

## Estructura

```
QuickInsight/
├── quick_insight.py    # Lógica principal (extracción + resumen + salida)
├── requirements.txt
└── .env.example
```
