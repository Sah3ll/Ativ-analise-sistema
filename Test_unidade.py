"""
Software B - Caixa Inteligente de Mercado (versão 1.0)
Atividade: Níveis de Teste de Software
"""

catalogo = {
    "101": {"nome": "Arroz 5kg", "preco": 25.00, "estoque": 10},
    "102": {"nome": "Feijão 1kg", "preco": 8.50, "estoque": 20},
    "103": {"nome": "Leite 1L", "preco": 5.00, "estoque": 30},
    "104": {"nome": "Café 500g", "preco": 15.00, "estoque": 5},
    "105": {"nome": "Refrigerante 2L", "preco": 9.00, "estoque": 12},
}

carrinho = {}  # {"codigo": quantidade}


def adicionar_item(carrinho, codigo, quantidade):
    """Adiciona um produto ao carrinho. Retorna (sucesso, mensagem)."""
    if codigo not in catalogo:
        return False, "Produto não encontrado."
    carrinho[codigo] = quantidade
    return True, "Item adicionado ao carrinho."


def calcular_subtotal(carrinho):
    """Soma preço x quantidade de todos os itens do carrinho."""
    total = 0
    for codigo, qtd in carrinho.items():
        total += catalogo[codigo]["preco"] * qtd
    return round(total, 2)


def aplicar_desconto(subtotal):
    """Aplica desconto em compras grandes."""
    if subtotal > 100:
        return round(subtotal - 10, 2)
    return subtotal


def calcular_troco(total, valor_pago):
    """Calcula o troco a devolver ao cliente."""
    return round(total - valor_pago, 2)


def finalizar_compra(carrinho, valor_pago):
    """Fecha a compra, calcula o troco e atualiza o estoque.
    Retorna (sucesso, total, troco)."""
    subtotal = calcular_subtotal(carrinho)
    total = aplicar_desconto(subtotal)
    troco = calcular_troco(total, valor_pago)
    for codigo in carrinho:
        catalogo[codigo]["estoque"] -= 1
    carrinho.clear()
    return True, total, troco


def ler_numero(texto, tipo):
    try:
        return tipo(input(texto).replace(",", "."))
    except ValueError:
        return None


def main():
    while True:
        print("\n=== CAIXA INTELIGENTE ===")
        print("1 - Ver produtos")
        print("2 - Adicionar item ao carrinho")
        print("3 - Ver carrinho")
        print("4 - Finalizar compra")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            for cod, p in catalogo.items():
                print(f"{cod} - {p['nome']} | R$ {p['preco']:.2f} | estoque: {p['estoque']}")
        elif opcao == "2":
            cod = input("Código do produto: ").strip()
            qtd = ler_numero("Quantidade: ", int)
            if qtd is None:
                print("Valor numérico inválido.")
            else:
                print(adicionar_item(carrinho, cod, qtd)[1])
        elif opcao == "3":
            if not carrinho:
                print("Carrinho vazio.")
            for cod, qtd in carrinho.items():
                p = catalogo[cod]
                print(f"{p['nome']} x{qtd} = R$ {p['preco'] * qtd:.2f}")
            print(f"Subtotal: R$ {calcular_subtotal(carrinho):.2f}")
        elif opcao == "4":
            pago = ler_numero("Valor pago (R$): ", float)
            if pago is None:
                print("Valor numérico inválido.")
            else:
                ok, total, troco = finalizar_compra(carrinho, pago)
                print(f"Total a pagar: R$ {total:.2f}")
                print(f"Troco: R$ {troco:.2f}")
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()