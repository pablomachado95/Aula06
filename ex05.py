i = 1
while i <= 5:
    nome = input(f"{i}º Nome: ")
    notas = []  # Criamos a lista para guardar as notas
    for j in range(1, 4):
        nota = float(input(f"Digite a nota {j}: "))
        notas.append(nota)  # Adiciona cada nota à lista
    media = sum(notas) / len(notas)  # Calcula a média usando a lista
    print(f"Média de {nome}: {media}\n")
    i += 1
    