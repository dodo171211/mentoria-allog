def adicionar_tarefa(tarefas, tarefa):
    tarefas.append(tarefa)


def remover_tarefa(tarefas, posicao):
    return tarefas.pop(posicao)


def iniciar():
    tarefas = []

    print("=== LISTA DE TAREFAS ===")

    while True:
        print("\n1 - Adicionar tarefa")
        print("2 - Ver tarefas")
        print("3 - Remover tarefa")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            tarefa = input("Digite a tarefa: ")
            adicionar_tarefa(tarefas, tarefa)
            print("Tarefa adicionada!")

        elif opcao == "2":
            if len(tarefas) == 0:
                print("Nenhuma tarefa ainda.")
            else:
                for i in range(len(tarefas)):
                    print(f"{i + 1}. {tarefas[i]}")

        elif opcao == "3":
            numero = input("Número da tarefa para remover: ")
            if numero.isdigit() and 1 <= int(numero) <= len(tarefas):
                removida = remover_tarefa(tarefas, int(numero) - 1)
                print(f"Tarefa '{removida}' removida!")
            else:
                print("Número inválido!")

        elif opcao == "0":
            print("Até mais!")
            break

        else:
            print("Opção inválida!")

    input("\nAperte Enter para fechar...")


if __name__ == "__main__":
    iniciar()
