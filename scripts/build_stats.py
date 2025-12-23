import json
import requests
import time

with open("pokemon_data.json", 'r', encoding="utf-8") as f:
    data = json.load(f)

traducao_stats = {
    "hp": "hp",
    "attack": "ataque",
    "defense": "defesa",
    "special-attack": "ataque especial",
    "special-defense": "defesa especial",
    "speed": "velocidade"
}

for nome, info in data.items():
    print(f"Pegando stats de {nome}")

    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
    resposta = requests.get(url)

    if resposta.status_code != 200:
        print(f"Erro ao buscar {nome}: {resposta.status_code}")
        continue

    pokemon_api = resposta.json()

    stats = {
        traducao_stats[stat["stat"]["name"]]: stat["base_stat"]
        for stat in pokemon_api["stats"]
    }

    info["stats"] = stats

    time.sleep(2)

with open("pokemon_data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Finalizado! Stats adicionados com sucesso.")
