# QuickInsight

Resumidor de vídeos y artículos desde la terminal. Le pasas un enlace de YouTube o un artículo largo, y te devuelve los **3 puntos clave** y una **conclusión** sin salir de la terminal.

## Qué hace

1. Extrae el texto según el tipo de enlace:
   - **YouTube**: la transcripción del vídeo (`youtube_transcript_api`)
   - **Artículo**: el texto completo (`newspaper3k`, con fallback a `BeautifulSoup`)
2. Se queda con las frases más relevantes del texto y las ordena por orden de aparición.
3. Muestra el resumen en la terminal (`rich`) y/o lo guarda en un archivo.

Todo el procesamiento es local: no se envían tus datos a ningún servicio.

## Requisitos

- Python 3.8+
- pip

## Instalación

```bash
git clone https://github.com/LopezDev7/QuickInsight.git
cd QuickInsight
pip install -r requirements.txt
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
| `--save`    | Guardar la salida en un archivo                          | —                        |
| `--output`  | Ruta del archivo de salida                               | —                        |

### Ejemplos

```bash
# Solo salida en terminal
python quick_insight.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format terminal

# Guardar el resumen en un archivo
python quick_insight.py --url "https://ejemplo.com/un-articulo" --format text --output resumen.txt
```

## Estructura

```
QuickInsight/
├── quick_insight.py    # Extracción, resumen y salida
└── requirements.txt
```
