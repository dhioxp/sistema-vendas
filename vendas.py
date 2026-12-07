clientes = ["Maria", "Ana"]
telefones = ["99999-1111", "98888-2222"]
documentos = ["123.456.789-00", "987.654.321-00"]
emails = ["maria@email.com", "ana@email.com"]
ceps = ["38400-000", "38400-100"]
ruas = ["Rua das Flores", "Rua das Palmeiras"]
numeros = [123, 45]
bairros = ["Centro", "Santa Mônica"]

itens = ["Capacitor", "Compressor", "Filtro", "Termostato", "Fusivel"]
quantidades = [7, 6, 8, 10, 0]
precos = [10, 300, 100, 50, 5]

cliente_venda = input("Nome do cliente: ")
item_venda = input("Item: ")
quantidade_pedida = int(input("Quantidade: "))

cliente_encontrado = False

for cliente in clientes:
    if cliente == cliente_venda:
        cliente_encontrado = True

if cliente_encontrado:
    item_encontrado = False
    for posicao, item in enumerate(itens):
        if item == item_venda:
            item_encontrado = True
            if quantidade_pedida <= quantidades[posicao]:
                total_venda = quantidade_pedida * precos[posicao]
                print("Valor total: R$", total_venda)
                resposta = input("Cliente aceita? (sim/nao): ")
                if resposta == "sim":
                    quantidades[posicao] = quantidades[posicao] - quantidade_pedida
                    print("Venda efetivada")
                    print("Estoque restante:", quantidades[posicao])
                else:
                    print("Venda não efetivada")
            else:
                print("Erro, a venda não foi concluída. Estoque insuficiente para prosseguir, reveja o carrinho")
    if not item_encontrado:
        print("Item não encontrado")
else:
    print("Cliente não encontrado")
