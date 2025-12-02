from deep_translator import GoogleTranslator
import tkinter as tk
from tkinter import font as tkfont

def translate_text():
    text = input_box.get("1.0", tk.END).strip()
    if not text:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "Please enter some text.")
        return

    mode = mode_var.get()
    if mode == "EN → TE":
        source_lang = "en"
        target_lang = "te"
        output_label.config(text="Telugu translation:")
    else:
        source_lang = "te"
        target_lang = "en"
        output_label.config(text="English translation:")

    translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, translated)
def clear_text():
    input_box.delete("1.0", tk.END)
    output_box.delete("1.0", tk.END)

root = tk.Tk()
root.title("AI Language Translator - English ↔ Telugu")
root.geometry("600x450")
root.configure(bg="#f0f4ff")

app_font = tkfont.Font(family="Segoe UI", size=10)

title_label = tk.Label(
    root,
    text="AI Language Translator (English ↔ Telugu)",
    bg="#304ffe",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    pady=8
)
title_label.pack(fill="x")

mode_var = tk.StringVar(value="EN → TE")

mode_label = tk.Label(root, text="Select mode:", bg="#f0f4ff", font=app_font)
mode_label.pack(pady=(10, 0))

mode_menu = tk.OptionMenu(root, mode_var, "EN → TE", "TE → EN")
mode_menu.config(font=app_font)
mode_menu.pack()

input_label = tk.Label(root, text="Enter text:", bg="#f0f4ff", font=app_font)
input_label.pack(pady=(10, 0))

input_box = tk.Text(root, height=5, width=60, font=app_font)
input_box.pack(pady=(0, 5))

button_frame = tk.Frame(root, bg="#f0f4ff")
button_frame.pack(pady=5)

translate_button = tk.Button(
    button_frame,
    text="Translate",
    command=translate_text,
    bg="#304ffe",
    fg="white",
    font=app_font,
    width=12
)
translate_button.pack(side="left", padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    bg="#e0e0e0",
    fg="black",
    font=app_font,
    width=8
)
clear_button.pack(side="left", padx=5)

output_label = tk.Label(root, text="Translation:", bg="#f0f4ff", font=app_font)
output_label.pack(pady=(10, 0))

output_box = tk.Text(root, height=5, width=60, font=app_font)
output_box.pack(pady=(0, 10))

root.mainloop()