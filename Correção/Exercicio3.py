somador = 0
contador = 0

while True:
    n = int(input("Digite um número: "))
    
    # Verificação
    if n == 0:
        break
    
    # somador = somador + n
    somador += n

    # contador = contador + 1
    contador += 1

if contador > 0:
    media = somador / contador
else:
    media = 0

print(f"Soma: {somador}")
print(f"Média: {contador}")