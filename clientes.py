clientes = ["Maria"]
telefones = ["99999-1111"]
documentos = ["123.456.789-00"]
emails = ["maria@email.com"]
ceps = ["38400-000"]
ruas = ["Rua das Flores"]
numeros = [123]
bairros = ["Centro"]

try:
    arquivo = open("clientes.txt", "r")
    for linha in arquivo:
        partes = linha.strip().split(";")
        clientes.append(partes[0])
        telefones.append(partes[1])
        documentos.append(partes[2])
        emails.append(partes[3])
        ceps.append(partes[4])
        ruas.append(partes[5])
        numeros.append(int(partes[6]))
        bairros.append(partes[7])
    arquivo.close()
except FileNotFoundError:
    print("Arquivo de clientes ainda não existe, começando só com a Maria")


novo_nome = input("Nome do novo cliente: ")

if novo_nome in clientes:
    print("Cliente já cadastrado")
else:
    novo_telefone = input("Telefone: ")
    while len(novo_telefone) != 11 or not novo_telefone.isdigit():
        print("Informação inválida ou incorreta, tente novamente")
        novo_telefone = input("Telefone: ")

    novo_documento = input("CPF ou CNPJ: ")
    while len(novo_documento) != 11 or not novo_documento.isdigit():
        print("Informação inválida ou incorreta, tente novamente")
        novo_documento = input("CPF ou CNPJ: ")

    novo_email = input("E-mail: ")
    while "@" not in novo_email or (not novo_email.endswith(".com") and not novo_email.endswith(".com.br")):
        print("Informação inválida ou incorreta, tente novamente")
        novo_email = input("E-mail: ")

    novo_cep = input("CEP: ")
    while len(novo_cep) != 8 or not novo_cep.isdigit():
        print("Informação inválida ou incorreta, tente novamente")
        novo_cep = input("CEP: ")

    nova_rua = input("Rua: ")
    novo_numero = int(input("Número: "))
    novo_bairro = input("Bairro: ")

    clientes.append(novo_nome)
    telefones.append(novo_telefone)
    documentos.append(novo_documento)
    emails.append(novo_email)
    ceps.append(novo_cep)
    ruas.append(nova_rua)
    numeros.append(novo_numero)
    bairros.append(novo_bairro)

    arquivo = open("clientes.txt", "a")
    arquivo.write(novo_nome + ";" + novo_telefone + ";" + novo_documento + ";" + novo_email + ";" + novo_cep + ";" + nova_rua + ";" + str(novo_numero) + ";" + novo_bairro + "\n")
    arquivo.close()

    print("Cliente cadastrado")


nome_procurado = input("Nome do cliente: ")
encontrado = False


for posicao, cliente in enumerate(clientes):

    if cliente == nome_procurado:

        encontrado = True

        print(True)

        print(cliente)

        print(telefones[posicao])

        print(documentos[posicao])

        print(emails[posicao])

        print(ceps[posicao])

        print(ruas[posicao])

        print(numeros[posicao])

        print(bairros[posicao])


if not encontrado:

    print(False)

    print("Cliente não encontrado")
