senha_admin = "Jarvis"
administrador_logado = False

senha_digitada = input("Senha do administrador (ou Enter para entrar como cliente): ")

if senha_digitada == senha_admin:
    administrador_logado = True
    print("Login de administrador feito")
else:
    print("Entrando como cliente")


itens = ["Capacitor", "Compressor", "Filtro", "Termostato", "Fusivel"]
quantidades = [7, 6, 8, 10, 0]
precos = [10, 300, 100, 50, 5]


if administrador_logado:
    novo_item = input("Nome do novo item: ")

    if novo_item in itens:
        print("Item já cadastrado")
    else:
        nova_quantidade = int(input("Quantidade: "))
        novo_preco = int(input("Preço: "))

        itens.append(novo_item)
        quantidades.append(nova_quantidade)
        precos.append(novo_preco)

        print("Item cadastrado")

    item_mudar = input("Qual item quer modificar? (ou Enter para pular): ")

    if item_mudar != "":
        item_encontrado = False
        for posicao, item in enumerate(itens):
            if item == item_mudar:
                item_encontrado = True
                o_que_mudar = input("O que quer mudar? (quantidade/preco): ")
                if o_que_mudar == "quantidade":
                    nova_quantidade = int(input("Nova quantidade: "))
                    quantidades[posicao] = nova_quantidade
                    print("Item modificado")
                elif o_que_mudar == "preco":
                    novo_preco = int(input("Novo preço: "))
                    precos[posicao] = novo_preco
                    print("Item modificado")
                else:
                    print("Opção inválida")
        if not item_encontrado:
            print("Item não encontrado")
else:
    print("Área de administrador. Acesso negado para cadastro de item")


print("Estoque:")
for posicao, item in enumerate(itens):
    print(item, quantidades[posicao], precos[posicao])
