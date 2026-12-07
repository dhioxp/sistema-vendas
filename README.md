# sistema-vendas

Sistema que estou montando para organizar as vendas da loja onde trabalho e, de quebra, aprender a programar.

A ideia é simples: cadastrar cliente, controlar o estoque e só fechar a venda quando tiver produto e o cliente aceitar o preço. Nada de vender o que não tem.

## O que tem aqui

- `estoque.py` — a primeira parte. É a regra do estoque: se o pedido for maior do que tem guardado, a venda não sai.
- `clientes.py` — o cadastro dos clientes e a busca por nome. Hoje tem a Maria e a Ana de exemplo.
- `vendas.py` — junta tudo: procura o cliente, procura o item no estoque, mostra o valor total e pergunta se o cliente aceita. Se aceitar, tira do estoque. Se não aceitar, fica tudo como estava.

## Como rodar

É só abrir qualquer um dos arquivos no Pydroid 3, no celular, e apertar para rodar. Cada arquivo funciona sozinho, porque cada um tem os dados que precisa dentro dele.

## E agora?

O sistema ainda está no começo. A próxima parte é juntar esses arquivos num sistema só, e depois testar tudo como se fosse um QA de verdade: tentar vender mais do que tem, buscar cliente que não existe, essas coisas.
