items_despensa = ['ARROZ', 'FEIJAO', 'FRANGO']

item_busca = str(input('Digite o item que você quer verificar: '))

if item_busca.upper() in items_despensa:
    print(f"já existe {item_busca} na despensa")
else:
    print(f"{item_busca} ainda precisa ser comprado")