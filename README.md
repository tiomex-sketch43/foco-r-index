---
title: Calculadora FOCO-R
emoji: 🧠
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.0.0
app_file: app.py
pinned: false
license: cc-by-4.0
---

# Calculadora FOCO-R: vulnerabilidad de la decisión al fraude

Herramienta divulgativa del modelo FOCO-R (Factores de Decisión,
Oportunidad/Presión, Cognición y Racionalización).

**Autor:** Juan Moisés de la Serna Tuya, doctor en Psicología, profesor de
Neurociencia y Psicología en UNIR y Universidad Francisco de Vitoria (España).
ORCID: [0000-0002-8401-8018](https://orcid.org/0000-0002-8401-8018) ·
Web: https://juanmoisesdelaserna.es ·
YouTube: https://www.youtube.com/@FocoRNeuroeconomiaMX

## Qué hace
Ocho preguntas de frecuencia (Nunca / Rara vez / A veces / A menudo / Siempre).
Los ítems 2 y 5 son protectores y puntúan al revés. Cada dimensión es la media
de sus dos ítems (0-4). Índice FOCO-R = (F+O+C+R)/16×100 (0-100).
Subíndice = dimensión/4×100. El resultado incluye la dimensión más cargada y
una pausa verificadora práctica. No se guarda ninguna respuesta.

## Aviso honesto
El índice trimestral FOCO-R está en **línea base** (primera oleada en curso).
No existen puntos de corte validados ni normas por población: el resultado es
orientativo y divulgativo, **no un diagnóstico** ni una medida clínica.

## Participa
Encuesta trimestral FOCO-R (2 minutos):
https://docs.google.com/forms/d/e/1FAIpQLSd_zwjCm3xIjJ7yBLiTXlgqQ-pJBedeCI7xoJcgS9B6Pgl-Cw/viewform

## Ejecución local
```bash
pip install -r requirements.txt
python app.py
python test_foco_r.py
```
Hardware: CPU gratuita de Hugging Face Spaces. Sin GPU, sin claves, sin datos.
