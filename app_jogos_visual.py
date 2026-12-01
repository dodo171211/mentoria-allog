import importlib
import tkinter as tk

# ---------- OS 3 PROJETOS (precisam estar na mesma pasta) ----------
adivinhe = importlib.import_module("1_adivinhe_o_numero")
ppt = importlib.import_module("2_pedra_papel_tesoura")
lista_tarefas = importlib.import_module("3_lista_de_tarefas")

# ---------- CORES E FONTE ----------
FUNDO = "#1e1e2e"
CARTAO = "#2a2a3d"
TEXTO = "#ffffff"
CINZA = "#a6adc8"
ROXO = "#8b5cf6"
AZUL = "#3b82f6"
VERDE = "#22c55e"
VERMELHO = "#ef4444"
AMARELO = "#f59e0b"
FONTE = "Segoe UI"

# ---------- JANELA PRINCIPAL ----------
janela = tk.Tk()
janela.title("Mini Apps em Python")
janela.geometry("460x640")
janela.configure(bg=FUNDO)
janela.resizable(False, False)

tarefas = []


# ---------- FUNÇÕES DE AJUDA ----------
def limpar_tela():
    for item in janela.winfo_children():
        item.destroy()
    janela.unbind("<Return>")


def criar_botao(pai, texto, cor, comando, tamanho=12):
    botao = tk.Button(pai, text=texto, command=comando, bg=cor, fg=TEXTO,
                      activebackground=cor, activeforeground=TEXTO,
                      font=(FONTE, tamanho, "bold"), relief="flat",
                      cursor="hand2", padx=15, pady=8)
    return botao


def criar_cabecalho(titulo, subtitulo):
    criar_botao(janela, "← Voltar", CARTAO, mostrar_menu, 10).pack(anchor="w", padx=20, pady=(20, 0))
    tk.Label(janela, text=titulo, bg=FUNDO, fg=TEXTO, font=(FONTE, 20, "bold")).pack(pady=(10, 0))
    tk.Label(janela, text=subtitulo, bg=FUNDO, fg=CINZA, font=(FONTE, 11)).pack(pady=(0, 20))


def criar_cartao(icone, titulo, descricao, cor, comando):
    cartao = tk.Frame(janela, bg=CARTAO, cursor="hand2")
    cartao.pack(fill="x", padx=30, pady=8)

    tk.Label(cartao, text=icone, bg=cor, fg=TEXTO, font=(FONTE, 20), width=3).pack(side="left", fill="y")

    textos = tk.Frame(cartao, bg=CARTAO)
    textos.pack(side="left", padx=15, pady=14)
    tk.Label(textos, text=titulo, bg=CARTAO, fg=TEXTO, font=(FONTE, 13, "bold")).pack(anchor="w")
    tk.Label(textos, text=descricao, bg=CARTAO, fg=CINZA, font=(FONTE, 10)).pack(anchor="w")

    tk.Label(cartao, text="›", bg=CARTAO, fg=CINZA, font=(FONTE, 22)).pack(side="right", padx=15)

    for item in [cartao, textos] + cartao.winfo_children() + textos.winfo_children():
        item.bind("<Button-1>", lambda evento: comando())


# ---------- TELA INICIAL ----------
def mostrar_menu():
    limpar_tela()
    tk.Label(janela, text="🎮", bg=FUNDO, fg=TEXTO, font=(FONTE, 40)).pack(pady=(40, 0))
    tk.Label(janela, text="Mini Apps", bg=FUNDO, fg=TEXTO, font=(FONTE, 26, "bold")).pack()
    tk.Label(janela, text="Escolha um projeto para abrir", bg=FUNDO, fg=CINZA, font=(FONTE, 11)).pack(pady=(0, 30))

    criar_cartao("🎯", "Adivinhe o Número", "Descubra o número secreto de 1 a 100", ROXO, tela_adivinhar)
    criar_cartao("✊", "Pedra, Papel e Tesoura", "Jogue contra o computador", AZUL, tela_ppt)
    criar_cartao("📝", "Lista de Tarefas", "Organize o que você precisa fazer", VERDE, tela_tarefas)

    tk.Label(janela, text="Usa as funções dos 3 projetos em Python", bg=FUNDO, fg=CINZA, font=(FONTE, 9)).pack(side="bottom", pady=15)


# ---------- JOGO 1: ADIVINHE O NÚMERO ----------
def tela_adivinhar():
    global numero_secreto, tentativas
    limpar_tela()
    criar_cabecalho("🎯 Adivinhe o Número", "Pensei em um número entre 1 e 100")

    numero_secreto = adivinhe.sortear_numero()
    tentativas = 0

    mensagem = tk.Label(janela, text="Faça seu primeiro palpite!", bg=FUNDO, fg=AMARELO, font=(FONTE, 15, "bold"))
    mensagem.pack(pady=10)

    campo = tk.Entry(janela, font=(FONTE, 22), justify="center", width=6, bg=CARTAO, fg=TEXTO,
                     insertbackground=TEXTO, relief="flat")
    campo.pack(pady=10, ipady=8)
    campo.focus()

    contador = tk.Label(janela, text="Tentativas: 0", bg=FUNDO, fg=CINZA, font=(FONTE, 11))

    def chutar():
        global tentativas
        entrada = campo.get()
        campo.delete(0, "end")

        if not entrada.isdigit():
            mensagem.config(text="Digite apenas números!", fg=VERMELHO)
            return

        palpite = int(entrada)
        tentativas = tentativas + 1
        contador.config(text=f"Tentativas: {tentativas}")

        resultado = adivinhe.verificar_palpite(palpite, numero_secreto)

        if resultado == "baixo":
            mensagem.config(text=f"{palpite} é muito baixo! ↑", fg=AZUL)
        elif resultado == "alto":
            mensagem.config(text=f"{palpite} é muito alto! ↓", fg=VERMELHO)
        else:
            mensagem.config(text=f"🎉 Acertou! Era o {numero_secreto}!", fg=VERDE)

    criar_botao(janela, "Chutar", ROXO, chutar).pack(pady=10)
    contador.pack(pady=5)
    criar_botao(janela, "Novo jogo", CARTAO, tela_adivinhar, 10).pack(pady=20)
    janela.bind("<Return>", lambda evento: chutar())


# ---------- JOGO 2: PEDRA, PAPEL E TESOURA ----------
def tela_ppt():
    global pontos_jogador, pontos_computador
    limpar_tela()
    criar_cabecalho("✊ Pedra, Papel e Tesoura", "Escolha sua jogada")

    pontos_jogador = 0
    pontos_computador = 0
    icones = {"pedra": "✊", "papel": "✋", "tesoura": "✌"}

    placar = tk.Label(janela, text="Você 0  x  0 Computador", bg=CARTAO, fg=TEXTO,
                      font=(FONTE, 15, "bold"), padx=20, pady=10)
    placar.pack(pady=10)

    jogadas = tk.Label(janela, text="❔  vs  ❔", bg=FUNDO, fg=TEXTO, font=(FONTE, 38))
    jogadas.pack(pady=10)

    resultado = tk.Label(janela, text="Quem vai ganhar?", bg=FUNDO, fg=CINZA, font=(FONTE, 14, "bold"))
    resultado.pack(pady=5)

    def jogar(jogador):
        global pontos_jogador, pontos_computador
        computador = ppt.jogada_do_computador()
        jogadas.config(text=f"{icones[jogador]}  vs  {icones[computador]}")

        vencedor = ppt.quem_ganhou(jogador, computador)

        if vencedor == "empate":
            resultado.config(text="Empate!", fg=AMARELO)
        elif vencedor == "jogador":
            resultado.config(text="Você ganhou a rodada!", fg=VERDE)
            pontos_jogador += 1
        else:
            resultado.config(text="O computador ganhou!", fg=VERMELHO)
            pontos_computador += 1

        placar.config(text=f"Você {pontos_jogador}  x  {pontos_computador} Computador")

    botoes = tk.Frame(janela, bg=FUNDO)
    botoes.pack(pady=20)
    criar_botao(botoes, "✊\nPedra", AZUL, lambda: jogar("pedra"), 13).pack(side="left", padx=6)
    criar_botao(botoes, "✋\nPapel", AZUL, lambda: jogar("papel"), 13).pack(side="left", padx=6)
    criar_botao(botoes, "✌\nTesoura", AZUL, lambda: jogar("tesoura"), 13).pack(side="left", padx=6)

    criar_botao(janela, "Zerar placar", CARTAO, tela_ppt, 10).pack(pady=10)


# ---------- JOGO 3: LISTA DE TAREFAS ----------
def tela_tarefas():
    limpar_tela()
    criar_cabecalho("📝 Lista de Tarefas", "Adicione, veja e remova tarefas")

    linha = tk.Frame(janela, bg=FUNDO)
    linha.pack(fill="x", padx=30)

    campo = tk.Entry(linha, font=(FONTE, 13), bg=CARTAO, fg=TEXTO, insertbackground=TEXTO, relief="flat")
    campo.pack(side="left", fill="x", expand=True, ipady=8)
    campo.focus()

    lista = tk.Listbox(janela, font=(FONTE, 12), bg=CARTAO, fg=TEXTO, selectbackground=VERDE,
                       relief="flat", highlightthickness=0, activestyle="none", height=10)
    lista.pack(fill="x", padx=30, pady=15)

    contador = tk.Label(janela, text="", bg=FUNDO, fg=CINZA, font=(FONTE, 10))
    contador.pack()

    def atualizar_lista():
        lista.delete(0, "end")
        for i in range(len(tarefas)):
            lista.insert("end", f"  {i + 1}. {tarefas[i]}")
        contador.config(text=f"{len(tarefas)} tarefa(s) na lista")

    def adicionar():
        tarefa = campo.get().strip()
        if tarefa == "":
            return
        lista_tarefas.adicionar_tarefa(tarefas, tarefa)
        campo.delete(0, "end")
        atualizar_lista()

    def remover():
        selecionada = lista.curselection()
        if len(selecionada) == 0:
            return
        lista_tarefas.remover_tarefa(tarefas, selecionada[0])
        atualizar_lista()

    criar_botao(linha, "+", VERDE, adicionar).pack(side="left", padx=(8, 0))
    criar_botao(janela, "Remover selecionada", VERMELHO, remover, 10).pack(pady=10)
    janela.bind("<Return>", lambda evento: adicionar())

    atualizar_lista()


# ---------- INÍCIO DO PROGRAMA ----------
mostrar_menu()
janela.mainloop()
