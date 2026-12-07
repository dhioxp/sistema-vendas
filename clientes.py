clientes = ["Maria"]

telefones = ["99999-1111"]

documentos = ["123.456.789-00"]

emails = ["maria@email.com"]

ceps = ["38400-000"]

ruas = ["Rua das Flores"]

numeros = [123]

bairros = ["Centro"]


clientes.append("Ana")

telefones.append("98888-2222")

documentos.append("987.654.321-00")

emails.append("ana@email.com")

ceps.append("38400-100")

ruas.append("Rua das Palmeiras")

numeros.append(45)

bairros.append("Santa Mônica")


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
