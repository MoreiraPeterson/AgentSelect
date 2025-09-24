import tkinter as tk
import random

valorant_agents = [
    "Astra", "Breach", "Brimstone", "Chamber", "Clove", "Cypher",
    "Deadlock", "Fade", "Gekko", "Harbor", "Iso", "Jett", "KAY/O",
    "Killjoy", "Neon", "Omen", "Phoenix", "Raze", "Reyna", "Sage",
    "Skye", "Sova", "Tejo", "Viper", "Waylay", "Yoru"
]

def select_agent():
    agent = random.choice(valorant_agents)
    label_result.config(text=f"Agente: {agent}")

# Cria Janela   
window = tk.Tk()
window.title("Seleciona Agentes")
window.geometry("300x200")

# Componentes
label_title = tk.Label(
    window,
    text="Seu agente para próxima partida!",
    font=("Arial", 12)
)
label_title.pack(pady=10)

#Botão com a chamada da função.
button_sort = tk.Button(
    window,
    text="Escolha",
    command=select_agent,
    font=("Arial", 12)
)
button_sort.pack(pady=10)

#Resultado
label_result = tk.Label(
    window,
    text="Agente: ???",
    font=("Arial", 14, "bold")
)
label_result.pack(pady=10)

#Mantém a janela em execução
window.mainloop()
