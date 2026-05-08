while True:
    nota = float(input("Digite uma nota [0 até 10]: "))
    
    if 0 <= nota <= 10:
        print(f"Nota {nota} registrado com sucesso")
        break
    print("Nota Inválida")