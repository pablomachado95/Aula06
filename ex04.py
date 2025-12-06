#mostrar os numeros dentro de uma lista 
numeros = []
qtde = int(input("Quer testar quantos numeros? " ))
for i in range(qtde):
    numero = int(input(f"Digite o {i+1}º numero: "))
    numeros.append(numero)
print (f"Numeros digitados: {numeros}")
print(f"Maior numero digitado na linha: {max(numeros)}")
print(f"Menor numero digitado na linha: {min(numeros)}")
print(f"Soma de numeros na lista: {sum(numeros)}")
print(f"Menor numero digitado na linha: {len(numeros)}")
print(f"Numeros em ordem crescente: {numeros}")
numeros.sort(reverse=True)
print(f"Numeros em ordem decrescente: {numeros}")


