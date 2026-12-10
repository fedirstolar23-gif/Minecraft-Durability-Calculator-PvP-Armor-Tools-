import tkinter as tk
from tkinter import ttk, messagebox

current_lang = "UA"

TEXTS = {
    "UA": {
        "title": "Калькулятор міцності броні",
        "lang_btn": "🌐 Мова: UA (Змінити на EN)",
        "server_lbl": "Оберіть сервер:",
        "servers": [
            "HolyWorld (Лайт / Класик)",
            "FunTime (Ванільна формула)",
            "ReallyWorld (Ванільна формула)",
            "SpookyTime / Інші (Ванільна)"
        ],
        "item_lbl": "Тип предмета:",
        "items": ["Броня", "Меч / Інструмент"],
        "dur_lbl": "Поточна міцність (число):",
        "unb_lbl": "Рівень чарів 'Незламність':",
        "calc_btn": "Розрахувати",
        "default_res": "Введіть дані та натисніть 'Розрахувати'",
        "err_title": "Помилка",
        "err_zero": "Міцність має бути більшою за 0!",
        "err_val": "Введіть коректне ціле число міцності!",
        "res_fmt": "Шанс зносу за удар: {:.1f}%\nВитримає ударів: ~{}\nПроти 'Руйнівника' (-25%): ~{}"
    },
    "EN": {
        "title": "Armor Durability Calculator",
        "lang_btn": "🌐 Language: EN (Switch to UA)",
        "server_lbl": "Select Server:",
        "servers": [
            "HolyWorld (Lite / Classic)",
            "FunTime (Vanilla formula)",
            "ReallyWorld (Vanilla formula)",
            "SpookyTime / Other (Vanilla)"
        ],
        "item_lbl": "Item Type:",
        "items": ["Armor", "Sword / Tool"],
        "dur_lbl": "Current Durability (number):",
        "unb_lbl": "'Unbreaking' Enchant Level:",
        "calc_btn": "Calculate",
        "default_res": "Enter values and click 'Calculate'",
        "err_title": "Error",
        "err_zero": "Durability must be greater than 0!",
        "err_val": "Please enter a valid integer for durability!",
        "res_fmt": "Wear chance per hit: {:.1f}%\nHits survived: ~{}\nAgainst 'Destroyer' (-25%): ~{}"
    }
}

def toggle_language():
    global current_lang
    current_lang = "EN" if current_lang == "UA" else "UA"
    t = TEXTS[current_lang]

    root.title(t["title"])
    btn_lang.config(text=t["lang_btn"])
    lbl_server.config(text=t["server_lbl"])
    lbl_item.config(text=t["item_lbl"])
    lbl_dur.config(text=t["dur_lbl"])
    lbl_unb.config(text=t["unb_lbl"])
    btn_calc.config(text=t["calc_btn"])

    srv_idx = combo_server.current()
    combo_server.config(values=t["servers"])
    combo_server.current(srv_idx if srv_idx >= 0 else 0)

    itm_idx = combo_item.current()
    combo_item.config(values=t["items"])
    combo_item.current(itm_idx if itm_idx >= 0 else 0)

    label_result.config(text=t["default_res"], fg="black")

def calculate():
    t = TEXTS[current_lang]
    try:
        durability = int(entry_durability.get())
        unbreaking = int(combo_unbreaking.get())
        srv_idx = combo_server.current()
        itm_idx = combo_item.current()

        if durability <= 0:
            messagebox.showerror(t["err_title"], t["err_zero"])
            return

        if srv_idx == 0:  # HolyWorld
            if itm_idx == 0:  # Armor
                save_chance = min(47 + (unbreaking * 10), 97)
                wear_chance = (100 - save_chance) / 100.0
            else:
                wear_chance = 1.0 / (unbreaking + 1)
        else:  # Vanilla servers
            if itm_idx == 0:  # Armor
                wear_chance = 0.6 + (0.4 / (unbreaking + 1))
            else:
                wear_chance = 1.0 / (unbreaking + 1)

        hits = durability / wear_chance
        hits_destroyer = hits / 1.25

        result_text = t["res_fmt"].format(wear_chance * 100, int(hits), int(hits_destroyer))
        label_result.config(text=result_text, fg="#1b5e20")

    except ValueError:
        messagebox.showerror(t["err_title"], t["err_val"])

root = tk.Tk()
root.title(TEXTS["UA"]["title"])
root.geometry("360x380")
root.resizable(False, False)

btn_lang = tk.Button(root, text=TEXTS["UA"]["lang_btn"], command=toggle_language, font=("Arial", 8), bg="#eeeeee")
btn_lang.pack(pady=(10, 0))

lbl_server = tk.Label(root, text=TEXTS["UA"]["server_lbl"], font=("Arial", 10, "bold"))
lbl_server.pack(pady=(10, 2))
combo_server = ttk.Combobox(root, values=TEXTS["UA"]["servers"], state="readonly", width=32)
combo_server.current(0)
combo_server.pack()

lbl_item = tk.Label(root, text=TEXTS["UA"]["item_lbl"], font=("Arial", 10, "bold"))
lbl_item.pack(pady=(10, 2))
combo_item = ttk.Combobox(root, values=TEXTS["UA"]["items"], state="readonly", width=32)
combo_item.current(0)
combo_item.pack()

lbl_dur = tk.Label(root, text=TEXTS["UA"]["dur_lbl"], font=("Arial", 10, "bold"))
lbl_dur.pack(pady=(10, 2))
entry_durability = tk.Entry(root, width=35, justify="center")
entry_durability.insert(0, "157")
entry_durability.pack()

lbl_unb = tk.Label(root, text=TEXTS["UA"]["unb_lbl"], font=("Arial", 10, "bold"))
lbl_unb.pack(pady=(10, 2))
combo_unbreaking = ttk.Combobox(root, values=["0", "1", "2", "3", "4", "5", "6", "7", "10"], state="readonly", width=32)
combo_unbreaking.current(4)
combo_unbreaking.pack()

btn_calc = tk.Button(root, text=TEXTS["UA"]["calc_btn"], command=calculate, bg="#2e7d32", fg="white", font=("Arial", 10, "bold"), width=20)
btn_calc.pack(pady=15)

label_result = tk.Label(root, text=TEXTS["UA"]["default_res"], font=("Arial", 10), justify="center")
label_result.pack(pady=5)

root.mainloop()
