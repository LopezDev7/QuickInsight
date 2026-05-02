#!/usr/bin/env python3
import os
import re
import sys
import argparse
from datetime import datetime
from urllib.parse import urlparse, parse_qs

from dotenv import load_dotenv
import requests
from youtube_transcript_api import YouTubeTranscriptApi
try:
    from newspaper import Article
    _NEWSPAPER_AVAILABLE = True
except Exception:
    Article = None
    _NEWSPAPER_AVAILABLE = False
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from typing import Optional

def is_youtube_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        return "youtube.com" in parsed.netloc or "youtu.be" in parsed.netloc
    except Exception:
        return False

def extract_text_from_youtube(url: str) -> str:
    video_id = None
    parsed = urlparse(url)
    if parsed.netloc in ("www.youtube.com", "youtube.com"):
        qs = parse_qs(parsed.query)
        if "v" in qs:
            video_id = qs["v"][0]
    if not video_id:
        if parsed.netloc == "youtu.be":
            video_id = parsed.path.lstrip("/")
    if not video_id:
        raise ValueError("No video id found in YouTube URL")
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
    text = " ".join([t["text"] for t in transcript_list])
    return text

def extract_text_from_web(url: str) -> str:
    # Fallback if newspaper is not available due to dependency issues (e.g., lxml_html_clean)
    if _NEWSPAPER_AVAILABLE and Article is not None:
        article = Article(url)
        article.download()
        article.parse()
        return article.text
    # Lightweight fallback using BeautifulSoup (no extra heavy dependencies)
    try:
        import requests as _requests
        from bs4 import BeautifulSoup as _BeautifulSoup
    except Exception as _e:
        raise RuntimeError("No newspaper and BeautifulSoup dependencies available for web extraction.") from _e
    resp = _requests.get(url, timeout=30)
    soup = _BeautifulSoup(resp.text, "html.parser")
    paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]
    return "\n".join(paragraphs)

def extract_text(url: str) -> str:
    if is_youtube_url(url):
        return extract_text_from_youtube(url)
    else:
        return extract_text_from_web(url)

def simple_extractive_summarize(text: str, n: int = 3):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if not sentences:
        return []
    if len(sentences) <= n:
        return [s.strip() for s in sentences]
    scored = [(len(s), s) for s in sentences]
    scored_sorted = sorted(scored, key=lambda x: x[0], reverse=True)
    top = [s for _, s in scored_sorted[:n]]
    top_sorted = sorted(top, key=lambda s: text.find(s))
    return [s.strip() for s in top_sorted]

def summarize_text(text: str, model: str = "groq") -> dict:
    api_url = os.getenv("SUMMARIZER_API_URL")
    api_key = os.getenv("SUMMARIZER_API_KEY")
    if api_url and api_key:
        payload = {
            "model": model,
            "text": text,
            "instructions": "Provide three key points and a concise actionable conclusion."
        }
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        try:
            resp = requests.post(api_url, json=payload, headers=headers, timeout=60)
            if resp.status_code == 200:
                data = resp.json()
                if "points" in data and isinstance(data["points"], list):
                    points = data["points"][:3]
                    actionable = data.get("conclusion", data.get("actionable", "Implement the three points in your workflow."))
                    return {"points": points, "conclusion": actionable}
                elif "summary" in data:
                    summary_text = data["summary"]
                    lines = [line.strip("- ").strip() for line in summary_text.splitlines() if line.strip()]
                    points = lines[:3]
                    actionable = "Aplica las tres ideas en tus próximos pasos."
                    return {"points": points, "conclusion": actionable}
        except Exception:
            pass
    points = simple_extractive_summarize(text, 3)
    actionable = "Aplica estas ideas en tu flujo de trabajo lo antes posible. Establece un plan de acción de 1 semana."
    return {"points": points, "conclusion": actionable}

def format_output(url: str, summary: dict) -> str:
    points = summary.get("points", [])
    conclusion = summary.get("conclusion", "")
    lines = []
    lines.append(f"Source: {url}")
    lines.append("")
    lines.append("Tres puntos clave:")
    for i, p in enumerate(points[:3], start=1):
        lines.append(f"  {i}. {p}")
    lines.append("")
    lines.append("Conclusión accionable:")
    lines.append(f"  {conclusion}")
    return "\n".join(lines)

def save_to_file(content: str, url: str, output_path: Optional[str] = None) -> str:
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"quickinsight_{timestamp}.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    return output_path

def display_in_terminal(content: str):
    console = Console()
    console.print(Panel(Markdown(content), title="QuickInsight", border_style="green"))

def main():
    parser = argparse.ArgumentParser(description="QuickInsight: resume contenido de videos/artículos en 3 puntos y una acción.")
    parser.add_argument("--url", required=True, help="URL del video de YouTube o artículo.")
    parser.add_argument("--save", action="store_true", help="Guardar salida en un archivo texto.")
    parser.add_argument("--output", help="Ruta de archivo de salida.")
    parser.add_argument("--format", choices=["terminal","text","both"], default="terminal", help="Formato de salida.")
    parser.add_argument("--model", choices=["groq","gemini"], default="groq", help="Modelo de resumen a usar (groq o gemini).")
    args = parser.parse_args()

    load_dotenv()

    console = Console()
    url = args.url
    console.print(f"[bold]Procesando:[/bold] {url}")

    try:
        text = extract_text(url)
    except Exception as e:
        console.print(f"[red]Error al extraer contenido: {e}[/red]")
        sys.exit(1)

    summary = summarize_text(text, model=args.model)
    output_text = format_output(url, summary)

    if args.format in ("terminal","both"):
        display_in_terminal(output_text)

    if args.save or args.format == "text" or args.output:
        out_path = save_to_file(output_text, url, output_path=args.output)
        console.print(f"[cyan]Salida guardada en:[/cyan] {out_path}")

if __name__ == "__main__":
    main()
