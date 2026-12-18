"""Calculadora FOCO-R — Hugging Face Spaces (CPU, Gradio).

Autor: Juan Moisés de la Serna Tuya, ORCID 0000-0002-8401-8018.
Herramienta divulgativa: el índice trimestral FOCO-R está en línea base,
sin puntos de corte validados; el resultado no es un diagnóstico.
"""
import gradio as gr

from foco_r import DIMENSIONES, ITEMS, PAUSAS, banda, calcular

ESCALA = ["Nunca", "Rara vez", "A veces", "A menudo", "Siempre"]

ENCABEZADO = """
# Calculadora FOCO-R: ¿qué tan vulnerable es tu decisión al fraude?

Responde ocho preguntas sobre cómo decides cuando algo te presiona. Recibirás tu
índice FOCO-R (0-100), los cuatro subíndices del modelo y tu pausa verificadora.

**Autor:** Juan Moisés de la Serna Tuya, doctor en Psicología, profesor de
Neurociencia y Psicología en UNIR y Universidad Francisco de Vitoria.
ORCID [0000-0002-8401-8018](https://orcid.org/0000-0002-8401-8018) ·
[juanmoisesdelaserna.es](https://juanmoisesdelaserna.es)

> Aviso honesto: el índice trimestral FOCO-R está en línea base (primera oleada
> en curso). No hay puntos de corte validados ni normas por población: tu
> resultado es orientativo y divulgativo, **no un diagnóstico** ni una medida
> clínica de riesgo. No se guarda ninguna respuesta.
"""

PIE = """
---
### Sigue participando
- **Encuesta trimestral FOCO-R** (línea base, 2 minutos):
  https://docs.google.com/forms/d/e/1FAIpQLSd_zwjCm3xIjJ7yBLiTXlgqQ-pJBedeCI7xoJcgS9B6Pgl-Cw/viewform
- **Web del autor:** https://juanmoisesdelaserna.es
- **YouTube FOCO-R:** https://www.youtube.com/@FocoRNeuroeconomiaMX

Método: 8 ítems de frecuencia 0-4; los ítems 2 y 5 son protectores y puntúan
al revés. Cada dimensión (F, O, C, R) es la media de sus dos ítems.
Índice = (F+O+C+R)/16×100. Subíndice = dimensión/4×100.
"""


def resultado(*respuestas):
    valores = [ESCALA.index(r) for r in respuestas]
    r = calcular(valores)
    lineas = [
        f"## Tu índice FOCO-R: {r['indice']:.0f} / 100 (vulnerabilidad orientativa {banda(r['indice'])})",
        "",
        "| Dimensión | Subíndice (0-100) |",
        "|---|---|",
    ]
    for clave in ["F", "O", "C", "R"]:
        lineas.append(f"| {clave} — {DIMENSIONES[clave]} | {r['subindices'][clave]:.0f} |")
    dom = r["dominante"]
    lineas += [
        "",
        f"**Tu dimensión más cargada: {dom} — {DIMENSIONES[dom]}.**",
        "",
        f"### Tu pausa verificadora\n{PAUSAS[dom]}",
        "",
        "Pausa general ante cualquier petición urgente de dinero o datos: "
        "**pausa, verifica por otro canal y decide después.**",
        "",
        "*Resultado orientativo, sin puntos de corte validados; no es un diagnóstico. "
        "El índice trimestral FOCO-R está en línea base.*",
    ]
    return "\n".join(lineas)


with gr.Blocks(title="Calculadora FOCO-R") as demo:
    gr.Markdown(ENCABEZADO)
    entradas = []
    for i, (clave, texto, _) in enumerate(ITEMS, start=1):
        entradas.append(
            gr.Radio(
                ESCALA,
                value="A veces",
                label=f"{i}. [{clave} — {DIMENSIONES[clave]}] {texto}",
            )
        )
    boton = gr.Button("Calcular mi índice FOCO-R", variant="primary")
    salida = gr.Markdown()
    boton.click(resultado, inputs=entradas, outputs=salida)
    gr.Markdown(PIE)

if __name__ == "__main__":
    demo.launch()
