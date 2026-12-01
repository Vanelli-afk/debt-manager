"Contrato" da API e como vou implementar

## GET /debts
Lista debitos existentes, cliente nao envia nada, recebe do servidor codigo 200 e a lista de debitos no formato:

```
[
  {
    "id": 1,
    "client": {
      "name": "Maria Souza",
      "cpf": "111.111.111-11",
      "email": "maria@example.com"
    },
    "address": {
      "zip_code": "88000-000",
      "number": "104",
      "complement": "Apto 2"
    },
    "debt_amount": 1000.00,
    "description": "Venda de frangos",
    "status": "Pending",
    "court_case_number": null,
    "receipt": null
  },
  {
    "id": 2,
    "client": {
      "name": "João Lima",
      "cpf": "222.222.222-22",
      "email": "joao@example.com"
    },
    "address": null,
    "debt_amount": 250.50,
    "description": "Conserto de equipamento",
    "status": "Paid",
    "court_case_number": null,
    "receipt": null
  }
]
```

- [ ] é a lista com todas as dívidas. Sem registros, a resposta é [].
- Cada { } dentro dela é uma dívida, e vira uma linha da sua tabela.
- Vírgula separa as dívidas, mas não vem depois da última.
- id identifica a linha. O botão excluir da segunda chamaria DELETE /debts/2.
- address: null indica que o endereço não foi informado.


## POST /debts
Cria dividas, cliente envia os dados sem o {id}, servidor devolve os dados do objeto com o id e codigo de resposta 201, no formato:

```
{
  "id": 1,

  "client": {
  "name": "Miguel Vanelli",
  "cpf": "670-119-230-96",
  "email": "banelli_migue@example.com"
  },

  "address": {
    "zip_code": "92030-640",
    "address_number": "104",
    "complement": "First house of the street"
  },

  "debt_amount": 1000,
  "description": "Chicken selling",
  "status": "Pending",
  "court_case_number": null,
  "receipt": null
}
```

## DELETE /debts/{id}
Serve apenas para deletar debitos, cliente deve enviar o debito{id} na url e o servidor nao retorna nada, so o codigo 204 se der certo ou 404 se n existir 