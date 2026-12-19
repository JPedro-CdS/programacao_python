aluno = input("Nome do Aluno:")
nota_1 = float(input("Primeira Nota").replace(",","."))
nota_2 = float(input("Segunda").replace(",","."))
nota_3 = float(input("Terceira").replace(",","."))
M = nota_1 + nota_2 + nota_3


print("Boletim Bacana")
print("")
print("P1", nota_1)
print("P2", nota_2)
print("P3", nota_3)
print(f"Média: {M/3:.2f}")