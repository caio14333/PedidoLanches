from cardapio import buscar_item 

_PROXIMO_ID_PEDIDO = 1

def _gerar_id_pedido():
    """Função interna para incrementar e retornar um novo ID de pedido."""
    global _PROXIMO_ID_PEDIDO
    novo_id = _PROXIMO_ID_PEDIDO
    _PROXIMO_ID_PEDIDO += 1
    return novo_id

def calcular_total(pedido, cardapio):
    """
    Calcula o total do pedido, aplica regras de desconto e verifica brinde.
    Atualiza o dicionário 'pedido' com 'subtotal', 'desconto', 'total', 'brinde' e 'quantidade_total_itens'.
    """
    subtotal = 0.0
    total_itens_vendidos = 0
    
    # 1. Calcular Subtotal e Total de Itens (Laço)
    for item_pedido in pedido["itens"]:
        item_cardapio = buscar_item(cardapio, item_pedido["id"])
        
        if item_cardapio:
            preco_unitario = item_cardapio["preco"]
            quantidade = item_pedido["quantidade"]
            subtotal += preco_unitario * quantidade
            total_itens_vendidos += quantidade
    
    total_final = subtotal
    desconto = 0.0
    brinde_ganho = False

    # 2. Aplicação de Regras (Condicionais)
    if subtotal > 50.00: # Regra 1: Desconto de 10%
        desconto = subtotal * 0.10
        total_final = subtotal - desconto
        print(f"Desconto de 10% aplicado! (R$ {desconto:.2f})")
    
    if total_itens_vendidos > 5: # Regra 2: Brinde
        brinde_ganho = True
        print(f"Parabéns! Você ganhou um brinde!")

    # 3. Atualiza o dicionário do pedido
    pedido["subtotal"] = subtotal
    pedido["desconto"] = desconto
    pedido["total"] = total_final
    pedido["brinde"] = brinde_ganho
    pedido["quantidade_total_itens"] = total_itens_vendidos
    
    return total_final, brinde_ganho

def novo_pedido(cardapio):
    """
    Permite ao usuário adicionar itens e cria um novo dicionário de pedido.
    """
    pedido = {
        "id": _gerar_id_pedido(),
        "itens": [], # Lista de dicionários
        "total": 0.0,
        "brinde": False,
        "subtotal": 0.0,
        "desconto": 0.0,
        "quantidade_total_itens": 0
    }
    
    print(f" Novo Pedido ID: {pedido['id']}")
    
    # Laço para permitir adição de múltiplos itens
    while True:
        try:
            id_item = int(input("Digite o ID do item a adicionar (0 para finalizar): "))
            
            if id_item == 0:
                break
                
            item_cardapio = buscar_item(cardapio, id_item)
            
            if item_cardapio is None: # Condicional: ID inválido
                print(" ID de item inválido. Tente novamente.")
                continue
                
            while True: # Laço de validação
                try:
                    quantidade = int(input(f"Quantas unidades de '{item_cardapio['nome']}' você deseja? "))
                    if quantidade > 0:
                        break
                    else:
                        print(" A quantidade deve ser maior que zero.")
                except ValueError:
                    print(" Entrada inválida para quantidade.")

            # Adiciona o item (dicionário) à lista 'itens'
            item_a_adicionar = {"id": id_item, "quantidade": quantidade}
            pedido["itens"].append(item_a_adicionar)
            print(f" Adicionado {quantidade}x {item_cardapio['nome']} ao pedido.")
            
        except ValueError:
            print(" Entrada inválida. Por favor, digite um número inteiro.")

    if not pedido["itens"]:
        print("Pedido vazio. Retornando ao menu principal.")
        _PROXIMO_ID_PEDIDO -= 1 
        return None

    # Recalcula o total com as regras
    calcular_total(pedido, cardapio)
    
    print(f" Pedido {pedido['id']} registrado com sucesso! Total: R$ {pedido['total']:.2f}")
    return pedido

def exibir_pedido(pedido, cardapio):
    """
    Mostra os detalhes de um pedido específico.
    """
    if not pedido:
        print(" Pedido não encontrado ou vazio.")
        return

    print(f" Detalhes do Pedido ID {pedido['id']}")
    
    # Laço para exibir item por item
    for item_pedido in pedido["itens"]:
        item_cardapio = buscar_item(cardapio, item_pedido["id"])
        
        if item_cardapio:
            nome = item_cardapio["nome"]
            preco_unitario = item_cardapio["preco"]
            quantidade = item_pedido["quantidade"]
            subtotal_item = preco_unitario * quantidade
            
            print(f" - {quantidade}x **{nome}** (R$ {preco_unitario:.2f} un.) = R$ {subtotal_item:.2f}")

    print(f"Subtotal: R$ {pedido['subtotal']:.2f}")
    
    if pedido["desconto"] > 0: 
        print(f"Desconto: R$ -{pedido['desconto']:.2f}")

    print(f"TOTAL FINAL: R$ {pedido['total']:.2f}")
    
    print(f" Brinde: {'Sim' if pedido['brinde'] else 'Não'}") 
 