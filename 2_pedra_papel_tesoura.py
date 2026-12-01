import random

opcoes = ["pedra", "papel", "tesoura"]
vence = {"pedra": "tesoura", "papel": "pedra", "tesoura": "papel"}


def jogada_do_computador():
    return random.choice(opcoes)


def quem_ganhou(jogador, computador):
    if jogador == computador:
        return "empate"
    elif vence[jogador] == computador:
        return "jogador"
    else:
        return "computador"


def jogar():
    pontos_jogador = 0
    pontos_computador = 0

    print("=== PEDRA, PAPEL E TESOURA ===")

    while True:
        jogador = input("\nEscolha pedra, papel ou tesoura (ou 'sair'): ").lower()

        if jogador == "sair":
            break

        if jogador not in opcoes:
            print("Opção inválida! Tente de novo.")
            continue

        computador = jogada_do_computador()
        print(f"O computador escolheu: {computador}")

        resultado = quem_ganhou(jogador, computador)

        if resultado == "empate":
            print("Empate!")
        elif resultado == "jogador":
            print("Você ganhou a rodada!")
            pontos_jogador += 1
        else:
            print("O computador ganhou a rodada!")
            pontos_computador += 1

        print(f"Placar -> Você: {pontos_jogador} | Computador: {pontos_computador}")

    print("\nFim de jogo! Obrigado por jogar.")
    input("\nAperte Enter para fechar...")


if __name__ == "__main__":
    jogar()
