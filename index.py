import tkinter as tk
from tkinter import simpledialog, messagebox

combatentes = {}

# Função para registrar combatente
def registrar_combatente():
    nome = simpledialog.askstring("Registrar Combatente", "Digite o nome do novo combatente:")
    if nome:
        nome = nome.strip().title()
        if nome in combatentes:
            messagebox.showerror("Erro", f"{nome} já está registrado.")
        else:
            combatentes[nome] = 0
            messagebox.showinfo("Sucesso", f"{nome} registrado com sucesso!")
    else:
        messagebox.showerror("Erro", "O nome não pode ser vazio.")

# Função para realizar combate
def realizar_combate():
    if len(combatentes) < 2:
        messagebox.showwarning("Aviso", "É necessário ter pelo menos dois combatentes registrados.")
        return

    nomes = list(combatentes.keys())

    # Janela de combate
    combate_win = tk.Toplevel(janela)
    combate_win.title("Realizar Combate")
    combate_win.geometry("400x500")
    combate_win.configure(bg="black")

    # Seleção de combatentes
    tk.Label(combate_win, text="Combatente 1", bg="black", fg="gold").pack()
    var1 = tk.StringVar(combate_win)
    var1.set(nomes[0])
    menu1 = tk.OptionMenu(combate_win, var1, *nomes)
    menu1.pack()

    tk.Label(combate_win, text="Combatente 2", bg="black", fg="gold").pack()
    var2 = tk.StringVar(combate_win)
    var2.set(nomes[1])
    menu2 = tk.OptionMenu(combate_win, var2, *nomes)
    menu2.pack()

    # Função para atualizar segunda lista quando escolher o primeiro combatente
    def atualizar_segunda_lista(*args):
        escolhido = var1.get()
        restantes = [n for n in nomes if n != escolhido]
        menu2['menu'].delete(0, 'end')
        for nome in restantes:
            menu2['menu'].add_command(label=nome, command=tk._setit(var2, nome))
        if restantes:
            var2.set(restantes[0])

    var1.trace("w", atualizar_segunda_lista)

    # Entradas de pontos para 3 rodadas
    entradas = []
    for rodada in range(1, 4):
        frame = tk.Frame(combate_win, bg="black")
        frame.pack(pady=5)
        tk.Label(frame, text=f"Rodada {rodada}", bg="black", fg="white").pack()
        e1 = tk.Entry(frame, width=10)
        e2 = tk.Entry(frame, width=10)
        tk.Label(frame, text="Combatente 1", bg="black", fg="gold").pack()
        e1.pack()
        tk.Label(frame, text="Combatente 2", bg="black", fg="gold").pack()
        e2.pack()
        entradas.append((e1, e2))

    # Botão para finalizar combate
    def finalizar():
        c1 = var1.get()
        c2 = var2.get()
        if c1 == c2:
            messagebox.showerror("Erro", "Os combatentes devem ser diferentes.")
            return

        try:
            for e1, e2 in entradas:
                p1 = int(e1.get() or 0)
                p2 = int(e2.get() or 0)
                combatentes[c1] += p1
                combatentes[c2] += p2
            messagebox.showinfo("Combate Finalizado",
                                f"{c1}: {combatentes[c1]} pontos\n{c2}: {combatentes[c2]} pontos")
            combate_win.destroy()
        except:
            messagebox.showerror("Erro", "Insira apenas números válidos.")

    tk.Button(combate_win, text="Finalizar Combate", command=finalizar, bg="gold").pack(pady=20)

# Função para exibir ranking
def exibir_ranking():
    ranking = sorted(combatentes.items(), key=lambda item: item[1], reverse=True)
    if not ranking:
        messagebox.showinfo("Ranking", "Nenhum combatente no ranking ainda.")
    else:
        texto = "\n".join([f"{i+1}º Lugar: {nome} - {pontos} pontos" for i, (nome, pontos) in enumerate(ranking)])
        messagebox.showinfo("Ranking Geral", texto)

# Interface principal
janela = tk.Tk()
janela.title("Sistema de Ranking de Combate")
janela.geometry("400x300")
janela.configure(bg="black")

# Botões
btn1 = tk.Button(janela, text="Registrar Combatente", command=registrar_combatente, width=30, bg="gold")
btn2 = tk.Button(janela, text="Realizar Combate", command=realizar_combate, width=30, bg="gold")
btn3 = tk.Button(janela, text="Exibir Ranking", command=exibir_ranking, width=30, bg="gold")
btn4 = tk.Button(janela, text="Sair", command=janela.destroy, width=30, bg="red", fg="white")

btn1.pack(pady=10)
btn2.pack(pady=10)
btn3.pack(pady=10)
btn4.pack(pady=10)

janela.mainloop()
