clientes = ["Maria"]

telefones = ["99999-1111"]

documentos = ["123.456.789-00"]

emails = ["maria@email.com"]

ceps = ["38400-000"]

ruas = ["Rua das Flores"]

numeros = [123]

bairros = ["Centro"]


novo_nome = input("Nome do novo cliente: ")
novo_telefone = input("Telefone: ")
novo_documento = input("CPF ou CNPJ: ")
novo_email = input("E-mail: ")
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
