print("I competição de programação dá Start")
ano = "II"
print(ano, "competição de programação da Start")
print(f"{ano} competição de programação da Start")
livro_ficcao = 8
livro_n_ficcao = 10
livro_infantil = 6
pontos_anamicaelly = livro_ficcao + livro_n_ficcao + livro_infantil
print(f"Os pontos totais do ana micaelly são {pontos_anamicaelly}")

while True:
    try:
        total_de_figurinhas = int(input("Digite o total de figurinhas: "))
        break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro para o total de figurinhas.")

while True:
    try:
        numero_de_amigos = int(input("Digite o número de amigos: "))
        break
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro para o número de amigos.")

figurinhas_amigo = total_de_figurinhas // (numero_de_amigos + 2)