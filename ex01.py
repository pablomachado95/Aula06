print ("Teste seu salario\n")
for i in range(1,4):
    print(f"----Funcionario {i}----")
    nome = input("Nome: ")
    salario = float(input("Salario: "))
    if salario > 3000:
        desconto = salario * 0.11
    else:
        desconto = salario * 0.09
    salariofinal = salario - desconto
    print("\n--Resultado--\n")
    print(f"Nome: {nome}")
    print(f"Salario: {salario:.2f}")
    print(f"Desconto: {desconto:.2f}")
    print(f"Final: {salariofinal:.2f}")
