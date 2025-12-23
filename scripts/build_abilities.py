import requests
import json
import time


def get_all_abilities():
    url = "https://pokeapi.co/api/v2/ability?limit=1000"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json().get("results", [])
    except requests.RequestException:
        return []


def process_abilities():
    abilities = get_all_abilities()
    data = {}

    for i, abi in enumerate(abilities, start=1):
        name = abi["name"]
        print(f"{i}/{len(abilities)} - Coletando {name}...")
        try:
            info = requests.get(abi["url"], timeout=10).json()
            for entry in info["effect_entries"]:
                if entry["language"]["name"] == "en":
                    original_text = entry["effect"]
                    data[name] = {
                        "original": original_text,
                        "traduzido": ""  # Campo vazio para tu preencher depois
                    }
                    break
        except requests.RequestException:
            data[name] = {
                "original": "Erro ao buscar",
                "traduzido": ""
            }
        time.sleep(0.2)

    return data


abilities = process_abilities()

with open("habilidades_dados.json", "w", encoding="utf-8") as f:
    json.dump(abilities, f, ensure_ascii=False, indent=4)
print("✅ Dados salvos com sucesso!")
