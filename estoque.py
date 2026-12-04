quantidade_em_estoque = 6
quantidade_pedida = 1

if quantidade_pedida > quantidade_em_estoque:
    print("Estoque insuficiente")
else:
    quantidade_em_estoque = quantidade_em_estoque - quantidade_pedida
    print("Venda efetivada")
    print(quantidade_em_estoque)