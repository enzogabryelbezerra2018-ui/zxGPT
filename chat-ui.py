import tkinter as tk
from tkinter import scrolledtext

# ---- função para adicionar bolhas de chat ----
def add_message(sender, message, is_user=False):
    bubble = tk.Frame(chat_frame, bg="#DCF8C6" if is_user else "#E8E8E8", padx=8, pady=5)
    
    text = tk.Label(
        bubble,
        text=f"{sender}: {message}",
        wraplength=300,
        justify="left",
        bg="#DCF8C6" if is_user else "#E8E8E8"
    )
    text.pack()

    bubble.pack(anchor="e" if is_user else "w", padx=10, pady=5)
    canvas.yview_moveto(1.0)

# ---- Resposta da IA (por enquanto dummy) ----
def ai_reply(user_text):
    return "Eu ainda sou um bebê IA 👶, mas estou aprendendo: " + user_text

# ---- Evento de enviar mensagem ----
def send_message(event=None):
    user_text = entry.get().strip()
    if user_text == "":
        return
    entry.delete(0, tk.END)

    add_message("Você", user_text, is_user=True)

    # resposta IA
    reply = ai_reply(user_text)
    add_message("IA", reply, is_user=False)

# ---- UI ----
root = tk.Tk()
root.title("IA Bebê Chat 🤖👶")

canvas = tk.Canvas(root, bg="white")
scrollbar = tk.Scrollbar(root, command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

chat_frame = tk.Frame(canvas, bg="white")
canvas.create_window((0, 0), window=chat_frame, anchor="nw")

def update_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

chat_frame.bind("<Configure>", update_scroll)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(fill="x", padx=5, pady=5)
entry.bind("<Return>", send_message)

btn_send = tk.Button(root, text="Enviar", command=send_message)
btn_send.pack(padx=5, pady=5)

root.mainloop()
