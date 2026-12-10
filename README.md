---
title: Stable Diffusion Image Generator
emoji: 🎨
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "6.9.0"
python_version: "3.12"
app_file: main.py
---

# Stable Diffusion Image Generator

Generate images from text using Stable Diffusion v1.5. The model loads on the first generation request. CPU inference is supported, and a Space with a dedicated GPU uses CUDA when available.

Run locally with `uv sync` followed by `uv run python main.py`. Use the download button to keep a copy of a generated image. Files saved to `outputs/` on Spaces can be lost when the app restarts.
