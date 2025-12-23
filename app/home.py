import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image
from pokechat import open_chat_screen


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.title("Dexbot")
root.geometry("1000x800")


def choose_pokemon(name):
    print(f"Você escolheu: {name}")


pokemons = [
    {"name": "Gardevoir", "image": "images/gardevoir.png", "type": "psychic"},
    {"name": "Arcanine", "image": "images/arcanine.png", "type": "fire"},
    {"name": "Charizard", "image": "images/charizard.png", "type": "fire"},
    {"name": "Eevee", "image": "images/eevee.png", "type": "normal"},
    {"name": "Pikachu", "image": "images/pikachu.png", "type": "electric"},
    {"name": "Lucario", "image": "images/lucario.png", "type": "fighting"},
    {"name": "Greninja", "image": "images/greninja.png", "type": "water"},
    {"name": "Gengar", "image": "images/gengar.png", "type": "ghost"},
    {"name": "Mimikyu", "image": "images/mimikyu.png", "type": "ghost"},
    {"name": "Lopunny", "image": "images/lopunny.png", "type": "normal"},
]

title_frame = ctk.CTkFrame(root)
title_frame.pack(fill="x", side="top")

title_label = ctk.CTkLabel(
    title_frame,
    text="Escolha seu assistente",
    font=("Arial", 28, "bold")
)
title_label.pack(pady=20)


frame = ctk.CTkFrame(root)
frame.pack(fill="both", expand=True, pady=20)

MIN_WIDTH_FOR_TITLE = 300


def update_title_visibility(event):
    if not title_frame.winfo_exists():
        return

    w = event.width

    if w < MIN_WIDTH_FOR_TITLE:        
        if title_frame.winfo_ismapped():
            title_frame.pack_forget()
    else:
        if not title_frame.winfo_ismapped():
            title_frame.pack(fill="x", side="top", before=frame)


root.bind("<Configure>", update_title_visibility)


def reorganize_grid(event=None):
    width = frame.winfo_width()
    button_space = 150
    columns = max(1, width // button_space)

    for idx, widget in enumerate(frame.winfo_children()):
        row = idx // columns
        col = idx % columns
        widget.grid_configure(row=row, column=col)


frame.bind("<Configure>", reorganize_grid)


for idx, p in enumerate(pokemons):
    img = Image.open(p["image"])

    photo = CTkImage(
        light_image=img,
        dark_image=img,
        size=(80, 80)
    )

    btn = ctk.CTkButton(
        frame,
        text=p["name"],
        image=photo,
        width=120,
        height=140,
        compound="top",
        corner_radius=12,
        fg_color="#1e1e1e",
        hover_color="#2f4f2f",
        command=lambda p=p: open_chat_screen(root, p)
    )

    btn.image = photo
    btn.grid(row=0, column=idx, padx=20, pady=20)


root.mainloop()
