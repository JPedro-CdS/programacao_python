nome = input("Digite seu nome: ")
print(f"Nome: {nome}")
valor = float(input("Digite um Valor: "))
quantidade = int(input("Digite uma quantidade: "))
total = valor * quantidade
print(f"Quantidade: {quantidade}") 
print(f"Valor por unidade: R$ {valor:.2f}".replace(".",","))
print(f"Total: R$ {total:.2f}".replace(".",","))