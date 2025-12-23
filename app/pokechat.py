import customtkinter as ctk
import json
from app.poke_info import get_pokemon_info_text


with open("pokemon_data.json", "r", encoding="utf-8") as f:
    pokemon_names = sorted(pokemon_data := json.load(f).keys())

TYPE_COLORS = {
    "fire": "#FF6B3D",
    "water": "#4A90E2",
    "grass": "#4CAF50",
    "electric": "#FFEB3B",
    "psychic": "#FF4081",
    "dark": "#3A3A3A",
    "fairy": "#FFB6E6",
    "ghost": "#7E57C2",
    "steel": "#B0BEC5",
    "dragon": "#6A1B9A",
    "ice": "#81D4FA",
    "normal": "#BDBDBD",
    "fighting": "#E57373",
    "poison": "#9C27B0",
    "ground": "#8D6E63",
    "rock": "#795548",
    "bug": "#8BC34A",
    "flying": "#90CAF9"
}


def open_chat_screen(root, pokemon):

    pokemon_name = pokemon["name"]
    pokemon_type = pokemon["type"]
    color = TYPE_COLORS.get(pokemon_type, "#2b2b2b")

    for widget in root.winfo_children():
        widget.destroy()

    main_frame = ctk.CTkFrame(root, fg_color=color)
    main_frame.pack(fill="both", expand=True)

    title = ctk.CTkLabel(
        main_frame,
        text=f"Conversando com: {pokemon_name}",
        font=("Arial", 26, "bold"),
        text_color="black" if pokemon_type == "electric" else "white"
    )
    title.pack(pady=15)

    scroll_frame = ctk.CTkScrollableFrame(
        main_frame,
        width=800,
        height=500,
        corner_radius=14,
        fg_color="#101010",
    )
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    chat_history = []

    def scroll_to_botton():
        try:
            scroll_frame._parent_canvas.yview_moveto(1.0)
        except:
            pass

    def add_message(sender, text):

        is_user = sender == "Você"

        if not is_user:
            bubble_color = color            
            txt_color = "black" if pokemon_type == "electric" else "white"
        else:
            bubble_color = "#2e2e2e"
            txt_color = "white"

        bubble = ctk.CTkFrame(
            scroll_frame,
            fg_color=bubble_color,
            corner_radius=14,
        )

        lbl = ctk.CTkLabel(
            bubble,
            text=text,
            justify="left",
            wraplength=600,
            font=("Arial", 16),
            text_color=txt_color
        )
        lbl.pack(padx=10, pady=6)

        bubble.pack(
            anchor="e" if is_user else "w",
            pady=5,
            padx=10,
            fill="none"
        )

        chat_history.append((sender, text))

        root.after(50, scroll_to_botton)

    input_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    input_frame.pack(fill="x", pady=10)    

    user_entry = ctk.CTkEntry(
        input_frame,
        placeholder_text="Digite uma mensagem...",
        font=("Arial", 16)
    )
    user_entry.pack(side="left", fill="x", expand=True, padx=10)
    
    suggestion_frame = ctk.CTkScrollableFrame(
        main_frame,
        fg_color="#1a1a1a",
        corner_radius=10,
        height=180
    )
    suggestion_frame.pack(fill="x", padx=20, pady=(0,10))
    suggestion_frame.pack_forget()

    def clear_suggestions():
        for w in suggestion_frame.winfo_children():
            w.destroy()
        suggestion_frame.pack_forget()

    def select_pokemon(name):
        user_entry.delete(0, "end")
        user_entry.insert(0, name)
        clear_suggestions()

    def update_suggestions(event=None):
        text = user_entry.get().lower().strip()

        clear_suggestions()

        if not text:
            return
        
        matches = [
            name for name in pokemon_names
            if name.startswith(text)
        ][:10]

        if not matches:
            return
        
        suggestion_frame.pack(fill="x", padx=20, pady=(0,10))

        for name in matches:
            btn = ctk.CTkButton(
                suggestion_frame,
                text=name,
                height=36,
                anchor="w",
                fg_color="transparent",
                hover_color="#2a2a2a",
                command=lambda n=name: select_pokemon(n)
            )
            btn.pack(fill="x", padx=10, pady=2)

    user_entry.bind("<KeyRelease>", update_suggestions)

    def send_message(event=None):
        text = user_entry.get().strip()
        if text == "":
            return

        add_message("Você", text)
        user_entry.delete(0, "end")

        info_text = get_pokemon_info_text(text)

        if "não encontrado" not in info_text:
            add_message(pokemon_name, info_text)
            return

    send_button = ctk.CTkButton(
        input_frame,
        text="Enviar",
        width=100,
        command=send_message,
        text_color="black"
    )

    send_button.pack(side="right", padx=10)

    root.bind("<Return>", send_message)