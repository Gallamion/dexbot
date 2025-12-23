import requests
import json
import time


session = requests.Session()


def get_all_pokemon():
    url = "https://pokeapi.co/api/v2/pokemon?limit=10000"
    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()
        return response.json().get("results", [])
    except requests.RequestException:
        return []


def build_type_chart():
    chart = {}
    type_list = session.get("https://pokeapi.co/api/v2/type", timeout=10).json()["results"]
    for t in type_list:
        name = t["name"]
        chart[name] = {}
        info = session.get(t["url"], timeout=10).json()

        # Inicializa multiplicadores
        for other in type_list:
            chart[name][other["name"]] = 1.0

        # Ajusta multiplicadores de acordo com relações de dano
        for rel in info["damage_relations"]["double_damage_from"]:
            chart[name][rel["name"]] *= 2
        for rel in info["damage_relations"]["half_damage_from"]:
            chart[name][rel["name"]] *= 0.5
        for rel in info["damage_relations"]["no_damage_from"]:
            chart[name][rel["name"]] *= 0

        time.sleep(0.05)
    return chart


TYPE_CHART = build_type_chart()


def get_pokemon_data(name):
    base_url = f"https://pokeapi.co/api/v2/pokemon/{name}"
    species_url = f"https://pokeapi.co/api/v2/pokemon-species/{name}"

    poke_data = {}

    try:
        r = session.get(base_url, timeout=10)
        r.raise_for_status()
        info = r.json()
    except requests.RequestException:
        return None

    # Tipos
    types = [t["type"]["name"] for t in info["types"]]
    poke_data["tipos"] = types

    # Habilidades
    abilities = [a["ability"]["name"] for a in info["abilities"]]
    poke_data["habilidades"] = abilities

    # Fraquezas
    def calculate_weaknesses(types, chart):
        all_types = chart.keys()
        final = {}
        for atk_type in all_types:
            multiplier = 1.0
            for def_type in types:
                if def_type not in chart:
                    continue
                multiplier *= chart[def_type].get(atk_type, 1.0)
            if multiplier > 1.0:
                final[atk_type] = multiplier
        return sorted(final.keys())

    poke_data["fraquezas"] = calculate_weaknesses(types, TYPE_CHART)

    # Evoluções
    try:
        sr = session.get(species_url, timeout=10)
        sr.raise_for_status()
        species_info = sr.json()
        evo_chain_url = species_info["evolution_chain"]["url"]

        er = session.get(evo_chain_url, timeout=10)
        er.raise_for_status()
        chain = er.json()["chain"]

        evolves_to = []
        actual = chain
        while actual:
            if actual["species"]["name"] == name:
                for evo in actual.get("evolves_to", []):
                    evolves_to.append(evo["species"]["name"])
                break
            elif actual["evolves_to"]:
                actual = actual["evolves_to"][0]
            else:
                break
        poke_data["evolui_para"] = evolves_to
    except requests.RequestException:
        pass

    return poke_data


def main():
    all_pokemons = get_all_pokemon()
    final_data = {}

    for i, poke in enumerate(all_pokemons, start=1):
        name = poke["name"]
        print(f"{i}/{len(all_pokemons)} - Buscando {name} ...")
        data = get_pokemon_data(name)
        if data:
            final_data[name] = data
        time.sleep(0.2)  # respeitar limite da API

    with open("pokemon_dados.json", "w", encoding="utf-8") as f:
        json.dump(final_data, f, ensure_ascii=False, indent=4)

    print("JSON completo salvo com sucesso")


if __name__ == "__main__":
    main()
