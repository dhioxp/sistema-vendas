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
else:
    print("Área de administrador. Acesso negado para cadastro de item")


print("Estoque:")
for posicao, item in enumerate(itens):
    print(item, quantidades[posicao], precos[posicao])
