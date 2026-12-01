#  Mini Apps em Python

Três projetos de iniciante em Python: um jogo de adivinhação, pedra-papel-tesoura e uma lista de tarefas. Cada um existe em duas versões, uma que roda **no terminal** e outra com **interface gráfica** feita em Tkinter.

##  Arquivos

| Arquivo | O que é |
|---|---|
| `1_adivinhe_o_numero.py` | Jogo de adivinhar o número (terminal) |
| `2_pedra_papel_tesoura.py` | Pedra, papel e tesoura contra o computador (terminal) |
| `3_lista_de_tarefas.py` | Lista de tarefas com menu (terminal) |
| `app_jogos_visual.py` | Os 3 projetos juntos, com interface gráfica |
| `MiniAppsVisual.exe` | Versão executável do app visual, para Windows |

##  Os projetos

###  Adivinhe o Número
O computador sorteia um número de 1 a 100. Você dá palpites e o jogo avisa se o número secreto é maior ou menor, até você acertar. No final, ele mostra quantas tentativas você usou.

**Conceitos:** `random`, `while`, `if/elif/else`, `break`, `continue`, conversão de texto em número com `int()`, validação com `isdigit()`.

###  Pedra, Papel e Tesoura
Você joga contra o computador, que escolhe a jogada dele ao acaso. O placar é atualizado a cada rodada, e o jogo continua até você digitar `sair`.

**Conceitos:** listas, dicionários, `random.choice()`, operador `in`, contadores com `+=`.

###  Lista de Tarefas
Um menu para adicionar, ver e remover tarefas.

**Conceitos:** listas, `append()`, `pop()`, `len()`, laço `for` com `range()`.

##  Como rodar

### Pelo executável (Windows, não precisa de Python)
Baixe o `MiniAppsVisual.exe` e dê dois cliques.

> Se aparecer o aviso "O Windows protegeu o computador", clique em **Mais informações → Executar assim mesmo**. Isso acontece com qualquer programa sem assinatura digital.

### Pelo Python
É preciso ter o [Python 3](https://www.python.org/downloads/) instalado. Nenhuma biblioteca extra é necessária, porque o Tkinter já vem com o Python.

```bash
# Versão com interface gráfica
python app_jogos_visual.py

# Versões de terminal
python 1_adivinhe_o_numero.py
python 2_pedra_papel_tesoura.py
python 3_lista_de_tarefas.py
```

##  Da versão de terminal para a versão visual

O app visual usa a mesma lógica dos projetos de terminal, mas troca a entrada e a saída de texto por elementos da janela:

| Terminal | Interface (Tkinter) |
|---|---|
| `print()` | `tk.Label` |
| `input()` | `tk.Entry` |
| digitar uma opção | `tk.Button` |
| `while True` | `janela.mainloop()` |

##  Como o .exe foi gerado

O executável foi criado com o [PyInstaller](https://pyinstaller.org/):

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name MiniAppsVisual app_jogos_visual.py
```

- `--onefile` junta tudo num único arquivo.
- `--windowed` faz o app abrir sem a janela do terminal.
