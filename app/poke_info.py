import json


def get_pokemon_info_text(pokemon_name):
    pokemon_name = pokemon_name.lower().strip()

    with open("pokemon_data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    if pokemon_name not in data:
        return f"Pokémon {pokemon_name} não encontrado"

    info = data[pokemon_name]
    lines = []

    lines.append(f"===== {pokemon_name.capitalize()} =====")

    types = info.get("tipos", [])
    if types:
        lines.append("\n Tipos:")
        for t in types:
            lines.append(f" * {t.capitalize()}")

    weaknesses = info.get("fraquezas", [])
    if weaknesses:
        lines.append("\n Fraquezas:")
        for w in weaknesses:
            lines.append(f" * {w.capitalize()}")

    abilities = info.get("habilidades", [])
    if abilities:
        lines.append("\n Habilidades:")
        for a in abilities:
            lines.append(f"* {a}")

    stats = info.get("stats", [])
    if stats:
        lines.append("\n stats base:")
        for x, y in stats.items():
            lines.append(f" {x.capitalize()}: {y}")

    evolve = info.get("evolui_para", [])
    conds = info.get("condição de evolução", [])

    if evolve:
        lines.append("\n Evolui para:")
        for evo in evolve:
            cond_text = "Sem condição egistrada"
            for c in conds:
                if c["para"] == evo:
                    cond_text = ", ".join(c["condições"])
                    break
            lines.append(f" * {evo.capitalize()} - {cond_text}")
    else:
        lines.append("\n Não possui evolução")

    return "\n".join(lines)
