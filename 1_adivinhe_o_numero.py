import random


def sortear_numero():
    return random.randint(1, 100)


def verificar_palpite(palpite, numero_secreto):
    if palpite < numero_secreto:
        return "baixo"
    elif palpite > numero_secreto:
        return "alto"
    else:
        return "acertou"


def jogar():
    numero_secreto = sortear_numero()
    tentativas = 0

    print("=== JOGO DE ADIVINHAR O NÚMERO ===")
    print("Pensei em um número entre 1 e 100. Tente adivinhar!")

    while True:
        entrada = input("Seu palpite: ")

        if not entrada.isdigit():
            print("Digite apenas números!")
            continue

        palpite = int(entrada)
        tentativas = tentativas + 1
        resultado = verificar_palpite(palpite, numero_secreto)

        if resultado == "baixo":
            print("Muito baixo! Tente um número maior.")
        elif resultado == "alto":
            print("Muito alto! Tente um número menor.")
        else:
            print(f"Parabéns! Você acertou em {tentativas} tentativas!")
            break

    input("\nAperte Enter para fechar...")


if __name__ == "__main__":
    jogar()
