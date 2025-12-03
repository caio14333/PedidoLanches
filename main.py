from cardapio import carregar_cardapio, exibir_cardapio
from pedidos import novo_pedido, exibir_pedido
from relatorios import listar_pedidos, buscar_pedido_por_id, relatorio_financeiro

def main():
    cardapio = carregar_cardapio()
    pedidos = []

    while True:
        print("\n--- Menu Principal ---")
        print("1. Exibir Cardápio")
        print("2. Fazer um Novo Pedido")
        print("3. Listar Pedidos")
        print("4. Buscar Pedido por ID")
        print("5. Relatório Financeiro")
        print("6. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            exibir_cardapio(cardapio)
        elif opcao == "2":
            pedido = novo_pedido(cardapio)
            if pedido:
                pedidos.append(pedido)
        elif opcao == "3":
            listar_pedidos(pedidos, cardapio)
        elif opcao == "4":
            id_pedido = int(input("Digite o ID do pedido: "))
            pedido = buscar_pedido_por_id(pedidos, id_pedido)
            exibir_pedido(pedido, cardapio)
        elif opcao == "5":
            relatorio_financeiro(pedidos)
        elif opcao == "6":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
