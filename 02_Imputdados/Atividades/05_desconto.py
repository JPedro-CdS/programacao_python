P = input("Produto: ")
Ç = float(input("Preço: "))
Q = int(input("Quantidade: "))
T = float(input("Desconto(%): "))
subtotal = Ç * Q
desconto = subtotal * T / 100
total = subtotal - desconto
print("Arrecadação real:", "R$", total)