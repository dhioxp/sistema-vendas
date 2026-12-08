nomes = ["Maria", "Luis"]
telefones = ["34988887777", "34977776666"]
cpfs = ["12345678901", "10987654321"]
emails = ["maria@email.com", "luis@email.com"]
ceps = ["38400100", "38400200"]
ruas = ["Rua das Flores", "Avenida Brasil"]
numeros = ["123", "456"]
bairros = ["Centro", "Santa Mônica"]

def cadastrar_cliente():
    nome = input("Nome: ")
    if nome in nomes:
        print("Cliente já cadastrado.")
        return
    while True:
        telefone = input("Telefone: ")
        if len(telefone) == 11 and telefone.isdigit():
            break
        print("Informação inválida ou incorreta, tente novamente")
    while True:
        cpf = input("CPF: ")
        if len(cpf) == 11 and cpf.isdigit():
            break
        print("Informação inválida ou incorreta, tente novamente")
    while True:
        email = input("E-mail: ")
        if "@" in email and (email.endswith(".com") or email.endswith(".com.br")):
            break
        print("Informação inválida ou incorreta, tente novamente")
    while True:
        cep = input("CEP: ")
        if len(cep) == 8 and cep.isdigit():
            break
        print("Informação inválida ou incorreta, tente novamente")
    rua = input("Rua: ")
    numero = input("Número: ")
    bairro = input("Bairro: ")
    nomes.append(nome)
    telefones.append(telefone)
    cpfs.append(cpf)
    emails.append(email)
    ceps.append(cep)
    ruas.append(rua)
    numeros.append(numero)
    bairros.append(bairro)
    print("Cliente cadastrado com sucesso")

def buscar_cliente():
    procurado = input("Nome do cliente: ")
    achado = False
    for posicao, nome in enumerate(nomes):
        if nome == procurado:
            print("Nome:", nomes[posicao])
            print("Telefone:", telefones[posicao])
            print("CPF:", cpfs[posicao])
            print("E-mail:", emails[posicao])
            print("CEP:", ceps[posicao])
            print("Rua:", ruas[posicao])
            print("Número:", numeros[posicao])
            print("Bairro:", bairros[posicao])
            achado = True
    if achado == False:
        print("Cliente não encontrado")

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
            cadastrar_cliente()
        elif opcao == "2":
            buscar_cliente()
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
