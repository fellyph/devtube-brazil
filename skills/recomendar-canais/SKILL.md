---
name: recomendar-canais
description: Recomenda canais brasileiros de tecnologia no YouTube por tema. Use quando alguém pedir canais, vídeos ou fontes de estudo em português sobre programação e tecnologia.
---

# Recomendar canais

1. Leia `data/channels.json` deste repositório. Sem o repositório local, use
   https://raw.githubusercontent.com/fellyph/devtube-brazil/master/data/channels.json
2. Filtre pelo campo `topics` de acordo com o pedido.
3. Sugira até 5 canais, com nome, link e temas.

## Regras

- Recomende apenas canais que estão no arquivo.
- Se não houver canal para o tema, diga isso e convide a pessoa a sugerir um via pull request.
- A lista não informa nível nem data do último vídeo: não invente essas informações.
