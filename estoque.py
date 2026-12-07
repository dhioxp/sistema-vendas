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

try:
    arquivo = open("estoque.txt", "r")
    itens = []
    quantidades = []
    precos = []
    for linha in arquivo:
        partes = linha.strip().split(";")
        itens.append(partes[0])
        quantidades.append(int(partes[1]))
        precos.append(int(partes[2]))
    arquivo.close()
except FileNotFoundError:
    print("Arquivo de estoque ainda não existe, criando com os itens iniciais")
    arquivo = open("estoque.txt", "w")
    for posicao, item in enumerate(itens):
        arquivo.write(item + ";" + str(quantidades[posicao]) + ";" + str(precos[posicao]) + "\n")
    arquivo.close()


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

        arquivo = open("estoque.txt", "a")
        arquivo.write(novo_item + ";" + str(nova_quantidade) + ";" + str(novo_preco) + "\n")
        arquivo.close()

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

        arquivo = open("estoque.txt", "w")
        for posicao, item in enumerate(itens):
            arquivo.write(item + ";" + str(quantidades[posicao]) + ";" + str(precos[posicao]) + "\n")
        arquivo.close()
else:
    print("Área de administrador. Acesso negado para cadastro de item")


print("Estoque:")
for posicao, item in enumerate(itens):
    print(item, quantidades[posicao], precos[posicao])
