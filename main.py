def formatar_preco(preco):
    return f"R$ {preco:.2f}"

def verificas_status_produto(produto):
    if produto['disponivel'] and produto['quantidade'] > 0:
        return f"O produto {produto['nome']} esta disponivel para venda com o preco {formatar_preco(produto['preco'])}."
    elif produto['disponivel'] and produto['quantidade'] == 0:
        return f"O produto {produto['nome']} esta esgotado no momento. O seu preco e {formatar_preco(produto['preco'])}."
    else:
        return f"O produto {produto['nome']} nao esta disponivel para venda no momento. O seu preco e {formatar_preco(produto['preco'])}."
    

    
catalogo_farm =[
        {'nome': 'Paracetamol', 'preco': 5.99, 'disponivel': True, 'quantidade': 20},
        {'nome': 'Ibuprofeno', 'preco': 7.49, 'disponivel': True, 'quantidade': 0},
        {'nome': 'Amoxicilina', 'preco': 12.99, 'disponivel': False, 'quantidade': 0},
    ]


print('--- Catalogo de Produtos Farmaceuticos ---')

for medicamento in catalogo_farm:
    status = verificas_status_produto(medicamento)
    print(status)
    print('------------------------------------------')