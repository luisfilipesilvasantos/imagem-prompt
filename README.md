# imagem-prompt

**Image Prompt Generator (AI Art)** — GUI PyQt5 que gera prompts detalhados para geradores de arte AI a partir de imagens, via Ollama (`qwen2.5vl:7b`).

## Funcionalidades

- Drag & drop de imagem (PNG, JPG, JPEG, WEBP)
- Envia a imagem em base64 para o modelo vision `qwen2.5vl:7b`
- Gera prompt detalhado: sujeito, ambiente, iluminação, estilo e modificadores técnicos

## Requisitos

```
PyQt5==5.15.11
requests==2.32.3
```

Ollama com o modelo `qwen2.5vl:7b` a correr em `http://localhost:11434`.

## Uso

```
pip install -r requirements.txt
python gui_app.py
```

Arrasta uma imagem e clica em **Generate Prompt**.

## Empacotamento (PyInstaller)

- `gui_app.spec` — spec para gerar o exe `gui_app.exe` (em `dist/`)
