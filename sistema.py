def abrir_clientes():
    while True:
        print("=== CLIENTES ===")
        print("1 - Cadastrar cliente")
        print("2 - Buscar cliente")
        print("0 - Voltar")
        opcao = input("Escolha uma opção: ")
        if opcao == "0":
            break
        elif opcao == "1":
            print("Cadastrando cliente...")
        elif opcao == "2":
            print("Buscando cliente...")
        else:
            print("Opção inválida")

while True:
    print("=== SISTEMA DE VENDAS ===")
    print("1 - Clientes")
    print("2 - Estoque")
    print("3 - Vendas")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "0":
        break
    elif opcao == "1":
        abrir_clientes()
    elif opcao == "2":
        print("Abrindo estoque...")
    elif opcao == "3":
        print("Abrindo vendas...")
    else:
        print("Opção inválida")
