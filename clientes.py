clientes = ["Maria", "Ana"]
telefones = ["99999-1111", "98888-2222"]
documentos = ["123.456.789-00", "987.654.321-00"]
emails = ["maria@email.com", "ana@email.com"]
ceps = ["38400-000", "38400-100"]
ruas = ["Rua das Flores", "Rua das Palmeiras"]
numeros = [123, 45]
bairros = ["Centro", "Santa Mônica"]

nome_procurado = "Ana"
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