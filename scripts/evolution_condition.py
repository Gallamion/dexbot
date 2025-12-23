# Adiciona as condições de evoluções dos poke
import json
import requests
import time


def get_evolution_condition(details):
    if not details:
        return ["condição desconhecida"]

    conditions = []
    for d in details:
        trigger = d["trigger"]["name"]

        if trigger == "level-up":
            if d.get("min_level"):
                conditions.append(f"nível {d['min_level']}")
            else:
                conditions.append("subir nível")
            if d.get("time_of_day"):
                conditions.append(f"durante o {d['time_of_day']}")
            if d.get("min_happiness"):
                conditions.append("com felicidade alta")
            if d.get("min_beauty"):
                conditions.append("com beleza alta")
            if d.get("location"):
                conditions.append(f"em {d['location']['name'].replace('-', ' ')}")
            if d.get("known_move"):
                conditions.append(f"sabendo o golpe {d['known_move']['name'].replace('-', ' ')}")
            if d.get("known_move_type"):
                conditions.append(f"sabendo golpe do tipo {d['known_move_type']['name']}")
            if d.get("gender") == 1:
                conditions.append("sendo fêmea")
            elif d.get("gender") == 2:
                conditions.append("sendo macho")
            if d.get("needs_overworld_rain"):
                conditions.append("precisa estar chovendo")

        elif trigger == "use-item" and d.get("item"):
            item = d["item"]["name"].replace("-", " ")
            conditions.append(f"usar item {item}")

        elif trigger == "trade":
            conditions.append("troca")
            if d.get("held_item"):
                conditions.append(f"segurando {d['held_item']['name'].replace('-', ' ')}")

        elif trigger == "shed":
            conditions.append("condição especial (shedinja)")

        else:
            conditions.append(trigger)

    return conditions if conditions else ["condição desconhecida"]


with open("pokemon_dados.json", "r", encoding="utf-8") as f:
    pokemon_data = json.load(f)

for i, name in enumerate(pokemon_data):
    print(f"{i+1}/{len(pokemon_data)} - Verificando {name}...")

    species_url = f"https://pokeapi.co/api/v2/pokemon-species/{name}"
    sr = requests.get(species_url)
    if sr.status_code != 200:
        continue

    species_info = sr.json()
    evo_chain_url = species_info["evolution_chain"]["url"]
    er = requests.get(evo_chain_url)
    if er.status_code != 200:
        continue

    chain = er.json()["chain"]
    condition = []
    found = False

    def search_chain(node):
        if node["species"]["name"] == name:
            evolutions = []
            for evo in node.get("evolves_to", []):
                details = evo.get("evolution_details", [])
                evo_name = evo["species"]["name"]
                evolutions.append({
                    "para": evo_name,
                    "condições": get_evolution_condition(details)
                })
            return evolutions

        for child in node.get("evolves_to", []):
            result = search_chain(child)
            if result:
                return result
        return None

    evolutions = search_chain(chain) or []
    pokemon_data[name]["condição de evolução"] = evolutions
    time.sleep(0.2)

with open("pokemon_dados.json", "w", encoding="utf-8") as f:
    json.dump(pokemon_data, f, ensure_ascii=False, indent=4)

print("Condições de evolução inseridas com sucesso")
