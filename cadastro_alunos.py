lista01 = []
lista02 = []

for i in range(3):
    nome = input("Digite o nome do aluno: ")
    nota = float(input("Digite a nota: "))

    lista01.append(nome)
    lista02.append(nota)

print("\n--- Resultado dos Alunos ---")

for i in range(3):
    print("\nAluno:", lista01[i])
    print("Nota:", lista02[i])

    if lista02[i] >= 7:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")
