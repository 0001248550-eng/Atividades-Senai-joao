nome = "Ana"
idade = 20
nota = 9.8
aprovado = True

print("Nome:", nome, "Idade:", idade, "Nota:", nota, "Situação:", aprovado)
x = 1
x = x + 2
x += 2

if nota >= 6:
    print("Aprovado")
elif nota >= 4:
    print("Recuperação")
else:
    print("Reprovado")
    
for i in range(1,11):
    print(F"5X{i} = {5*i}")
    
soma = 0
while True:
    num = int(input("Digite um número (0 para sair): "))
    soma += num
    print("Soma atual:", soma)
    if soma >- 100:
        break