# Jogo da Velha em Python

def exibir_tabuleiro(tabuleiro):
    print("\n")
    for i in range(3):
        print(" | ".join(tabuleiro[i]))
        if i < 2:
            print("--+---+--")
    print("\n")

def verificar_vitoria(tabuleiro, jogador):
    # Checar linhas
    for linha in tabuleiro:
        if all(celula == jogador for celula in linha):
            return True

    # Checar colunas
    for col in range(3):
        if all(tabuleiro[linha][col] == jogador for linha in range(3)):
            return True

    # Checar diagonais
    if all(tabuleiro[i][i] == jogador for i in range(3)):
        return True
    if all(tabuleiro[i][2-i] == jogador for i in range(3)):
        return True

    return False

def jogo_da_velha():
    tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
    jogador_atual = "X"

    for rodada in range(9):
        exibir_tabuleiro(tabuleiro)
        print(f"Vez do jogador {jogador_atual}")

        # Jogada
        while True:
            try:
                linha = int(input("Escolha a linha (0, 1, 2): "))
                coluna = int(input("Escolha a coluna (0, 1, 2): "))
                if tabuleiro[linha][coluna] == " ":
                    tabuleiro[linha][coluna] = jogador_atual
                    break
                else:
                    print("Essa posição já está ocupada, tente outra.")
            except (ValueError, IndexError):
                print("Entrada inválida! Use números entre 0 e 2.")

        # Verificar vitória
        if verificar_vitoria(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            print(f"🎉 Jogador {jogador_atual} venceu!")
            return

        # Trocar jogador
        jogador_atual = "O" if jogador_atual == "X" else "X"

    exibir_tabuleiro(tabuleiro)
    print("⚖️ O jogo terminou em empate!")

# Executar o jogo
jogo_da_velha()
