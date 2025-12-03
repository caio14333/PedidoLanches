def listar_pedidos(pedidos, cardapio):
    print(" Lista de Pedidos ")
    for pedido in pedidos:
        print(f"Pedido ID: {pedido['id']} - Total: R$ {pedido['total']:.2f}")

def buscar_pedido_por_id(pedidos, id_pedido):
    for pedido in pedidos:
        if pedido["id"] == id_pedido:
            return pedido
    return None

def relatorio_financeiro(pedidos):
    total_vendido = sum(pedido["total"] for pedido in pedidos)
    pedido_mais_caro = max(pedidos, key=lambda p: p["total"], default=None)
    total_itens = sum(pedido["quantidade_total_itens"] for pedido in pedidos)
    print(" Relatório Financeiro ")
    print(f"Total Vendido: R$ {total_vendido:.2f}")
    if pedido_mais_caro:
        print(f"Pedido Mais Caro: ID {pedido_mais_caro['id']} - R$ {pedido_mais_caro['total']:.2f}")
    print(f"Quantidade Total de Itens Vendidos: {total_itens}")
