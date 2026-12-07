nome_cliente = "Maria"
telefone_cliente = "99999-1111"
documento_cliente = "123.456.789-00"
email_cliente = "maria@email.com"
cep_cliente = "38400-000"
rua_cliente = "Rua das Flores"
numero_cliente = 1234
bairro_cliente = "Centro"

nome_procurado = "Maria"

if nome_procurado == nome_cliente:
    print(True)
    print(nome_cliente)
    print(telefone_cliente)
    print(documento_cliente)
    print(email_cliente)
    print(cep_cliente)
    print(rua_cliente)
    print(numero_cliente)
    print(bairro_cliente)
else:
    print(False)
    print("Cliente não encontrado")