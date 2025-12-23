***
# DexBot

## Como executar
```bash
pip install -r requirements.txt
python app/home.py
```
DexBot é uma Pokédex interativa com interface gráfica, onde o usuário pode conversar com um Pokémon assistente e obter informações detalhadas sobre tipos, fraquezas, habilidades, status base e evoluções.

Os dados utilizados são gerados previamente a partir da PokéAPI e armazenados localmente em arquivos JSON, evitando chamadas externas durante o uso do app.

O projeto foi desenvolvido em Python com foco em organização de código, separação de responsabilidades e evolução futura para IA/NLP.

## Funcionalidades
- Interface gráfica com CustomTkinter
- Chat estilo mensageiro
- Escolha de Pokémon assistente
- Autocomplete de nomes
- Exibição de:
  - Tipos
  - Fraquezas
  - Habilidades
  - Stats base
  - Evoluções
- Dados locais em JSON (offline)

## Tecnologias
- Python
- CustomTkinter
- Pillow
- JSON

## Estrutura
- `app/home.py`: tela inicial de seleção do Pokémon
- `app/pokechat.py`: interface e fluxo do chat
- `app/poke_info.py`: motor de geração de respostas
- `data/`: arquivos JSON com os dados dos Pokémon
- `images/`: imagens utilizadas na interface
