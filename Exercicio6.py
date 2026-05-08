faturamento = 0

def calc_desconto(valor):
    if subtotal > 500:
            desconto = subtotal * 0.15
    else:
        desconto = subtotal * 0.05
    return desconto

while True:
    print("------ MENU ------")
    print("1 - Registrar nova venda")
    print("2 - Fechar o Caixa")

    opcao = int(input("Digite uma opção: "))

    if opcao == 2:
        break
    if opcao == 1:
        print("Registrar nova venda")
        qtd = int(input("Digite a quantidade de itens diferentes: "))
        subtotal = 0

        for i in range(1, qtd +1):
            preco = float(input(f"Digite preço do item [{i}] R$: "))

            subtotal += preco

        total_venda = subtotal - calc_desconto(subtotal)
        faturamento += total_venda

        print(f"Subtotal da Venda R$: {subtotal:.2f}")
        print(f"Desconto Aplicado R$: {calc_desconto(subtotal):.2f}")
        print(f"Total da Venda R$: {total_venda:.2f}")

print(f"Faturamento Total : R$ {faturamento:.2f}")