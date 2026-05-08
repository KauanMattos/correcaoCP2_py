while True:
    n = int(input("Digite um número [1 até 10]: "))

    if n >= 1 and n <=10:
        for i in range(1, 11):
            print(f"{n} X {i} = {n * i}")
        break
    else:
        print("Valor fora do intervalo")