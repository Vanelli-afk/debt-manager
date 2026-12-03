# Sistema de Cadastro de Dívidas

Trabalho M3 de **Programação II** (Bacharelado em Ciência da Computação).
Um sistema web para cadastrar, listar e excluir dívidas de clientes, dividido em **dois projetos separados**: um servidor (API) e um cliente web.

## Como funciona

```
 NAVEGADOR (frontend, porta 5500)             SERVIDOR (backend, porta 8000)
┌─────────────────────────────┐   pedido     ┌──────────────────────────────┐
│ index.html  → estrutura     │ ───────────► │ main.py    → rotas /debts    │
│ style.css   → aparência     │  (fetch+JSON)│ schemas.py → validação       │
│ script.js   → lógica        │ ◄─────────── │ models.py  → tabela do banco │
│ localStorage→ cache         │   resposta   │ data.db    → arquivo SQLite  │
└─────────────────────────────┘    (JSON)    └──────────────────────────────┘
```

- O **cliente** envia e recebe dados somente por requisições assíncronas (`fetch`) em JSON.
- O **servidor** valida os dados e guarda tudo em um arquivo SQLite.
- Toda lista lida é copiada para o `localStorage`; se o servidor não responder, a tela usa esse cache.

## Tecnologias

| Parte | Tecnologias |
|-------|-------------|
| Servidor | Python, FastAPI, Pydantic, SQLAlchemy, SQLite |
| Cliente | HTML, CSS e JavaScript puro |

## Como executar

**1. Instalar as dependências** (na raiz do projeto)
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**2. Subir o servidor** (porta 8000)
```powershell
cd backend
uvicorn main:app --reload
```
A documentação interativa da API fica em http://localhost:8000/docs.

**3. Subir o cliente** (em outro terminal, porta 5500)
```powershell
cd frontend
python -m http.server 5500
```
Abra http://localhost:5500.

## API

| Operação | Método | URL | Sucesso | Erro |
|----------|--------|-----|---------|------|
| Listar | GET | `/debts` | 200 + lista | — |
| Cadastrar | POST | `/debts` | 201 + dívida criada (com `id`) | 422 (dados inválidos) |
| Excluir | DELETE | `/debts/{id}` | 204 (sem corpo) | 404 (não existe) |

Exemplo de dívida em JSON:
```json
{
  "id": 1,
  "client": { "name": "Maria Souza", "cpf": "111.111.111-11", "email": "maria@example.com" },
  "address": { "zip_code": "88000-000", "address_number": "104", "complement": "Apto 2" },
  "debt_amount": 1000.0,
  "description": "Venda de frangos",
  "status": "Pending",
  "court_case_number": null,
  "receipt": null
}
```

**Campos obrigatórios:** nome, CPF, e-mail, valor (maior que zero), descrição e situação (`Pending` ou `Paid`).
**Campos opcionais:** CEP, número, complemento, número do processo e comprovante em PDF (enviado como texto base64).

## Requisitos do trabalho

| Requisito | Onde é atendido |
|-----------|-----------------|
| a. POST, GET e DELETE (sem atualização) | `backend/main.py` |
| b. Serviços web assíncronos com retorno em JSON | `frontend/script.js` (`fetch` com `async/await`) |
| c. Dados lidos no `localStorage`, usado como cache | função `loadDebts` em `frontend/script.js` |
| d. Persistência em memória secundária | SQLite em `backend/database/data.db` |
| e. Validação no cliente e no servidor | `validate` em `script.js` e `backend/schemas.py` |
| f. Servidor e cliente como projetos distintos | pastas `backend/` e `frontend/`, portas diferentes |

## Como testar

1. Cadastre uma dívida pelo formulário e veja a linha aparecer na tabela.
2. Deixe o nome vazio e envie: o cliente recusa.
3. Exclua uma dívida com o botão **Delete**.
4. Desligue o servidor (`Ctrl+C`) e recarregue a página: a tabela continua aparecendo, vinda do `localStorage`.

## Estrutura

```
backend/
  main.py          rotas da API (GET, POST, DELETE) e CORS
  models.py        tabela do banco
  schemas.py       formato e validação do JSON
  dependencies.py  sessão do banco
frontend/
  index.html       formulário e tabela
  style.css        estilos
  script.js        lógica do cliente
```

## Próximas etapas

Como evolução do projeto, estas etapas podem ser implementadas gradualmente:

1. Corrigir e revisar os fluxos de cadastro e exclusão, incluindo respostas de erro da API.
2. Validar o formato do CPF e melhorar as mensagens de validação no formulário.
3. Adicionar testes para os schemas e para as operações GET, POST e DELETE.
4. Melhorar a busca e a navegação dos registros, por exemplo com filtros e paginação quando o volume de dados justificar.
5. Preparar a aplicação para publicação, configurando URLs, CORS e armazenamento de forma adequada ao ambiente de produção.
6. Integrar um agente de IA para consultar dívidas usando linguagem natural, com acesso somente de leitura.

## Integração futura com agente de IA

Uma integração possível é permitir perguntas como “quais dívidas estão pendentes?” ou “encontre a dívida pelo número do processo”. O agente interpretaria a pergunta e consultaria uma rota de busca da API; o backend aplicaria os filtros e devolveria apenas os campos necessários para responder.

Uma implementação gradual poderia seguir este fluxo:

1. Criar uma rota de consulta, por exemplo `GET /debts/search`, com filtros explícitos como situação, faixa de valor ou número do processo.
2. Fazer o backend validar os parâmetros e construir a consulta no SQLite. A busca deve retornar somente os dados necessários, evitando expor CPF, e-mail, endereço ou comprovante quando não forem relevantes.
3. Definir uma ferramenta de consulta para o agente que aceite critérios estruturados e chame essa rota. O agente deve explicar os resultados com base apenas nos registros retornados e indicar quando não encontrar correspondências.
4. Restringir a primeira versão a consultas. O agente não deve cadastrar nem excluir dívidas. Qualquer ação de escrita exigiria uma etapa separada de autorização e confirmação explícita.
5. Antes de disponibilizar dados reais, implementar autenticação e autorização no servidor, limitar o acesso aos registros permitidos e registrar consultas relevantes. A chave da integração com o provedor de IA deve ficar no backend, nunca no JavaScript do navegador.
6. Testar buscas com resultados, sem resultados e com critérios ambíguos, além de conferir que os dados pessoais desnecessários não aparecem nas respostas.

Essa integração é uma proposta para uma etapa futura; o sistema atual não inclui um agente de IA nem uma rota de busca especializada.
