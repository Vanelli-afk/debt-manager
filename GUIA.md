# GUIA — Trabalho M3: sistema de cadastro de dívidas com REST

Este guia mostra **o que fazer**, **em que ordem** e **onde aprender**. Ele não traz o código pronto: a ideia é você pesquisar, tentar, errar e entender.

**Como usar cada passo**

1. Leia o objetivo e os conceitos.
2. Estude os materiais antes de escrever código.
3. Tente fazer. Se travar, abra as dicas **uma de cada vez**.
4. Só avance quando o item "Pronto quando" funcionar.
5. Faça um commit.

---

## Sumário

- [O que o trabalho pede](#o-que-o-trabalho-pede)
- [Onde o projeto está hoje](#onde-o-projeto-está-hoje)
- [Passo 0 — Preparar o ambiente](#passo-0--preparar-o-ambiente)
- [Passo 1 — Entender HTTP e REST e desenhar a API](#passo-1--entender-http-e-rest-e-desenhar-a-api)
- [Passo 2 — Fazer o backend carregar sem erros](#passo-2--fazer-o-backend-carregar-sem-erros)
- [Passo 3 — Completar a modelagem e a persistência](#passo-3--completar-a-modelagem-e-a-persistência)
- [Passo 4 — Validar os dados no servidor](#passo-4--validar-os-dados-no-servidor)
- [Passo 5 — Implementar GET, POST e DELETE](#passo-5--implementar-get-post-e-delete)
- [Passo 6 — Separar cliente e servidor (e entender CORS)](#passo-6--separar-cliente-e-servidor-e-entender-cors)
- [Passo 7 — Listar as dívidas na tela](#passo-7--listar-as-dívidas-na-tela)
- [Passo 8 — Cadastrar pelo formulário](#passo-8--cadastrar-pelo-formulário)
- [Passo 9 — Excluir uma dívida](#passo-9--excluir-uma-dívida)
- [Passo 10 — Cache com localStorage](#passo-10--cache-com-localstorage)
- [Passo 11 — Comprovante em PDF](#passo-11--comprovante-em-pdf)
- [Passo 12 — Revisão e apresentação](#passo-12--revisão-e-apresentação)
- [Git: como os commits foram feitos](#git-como-os-commits-foram-feitos)

---

## O que o trabalho pede

| Item | Requisito | Passos |
|------|-----------|--------|
| a | Cadastrar, listar e excluir dívidas (**POST, GET, DELETE**; sem atualização) | 3, 5, 7, 8, 9 |
| b | Dados trafegam **só por serviços web**, de forma **assíncrona**, com retorno em **JSON** | 5, 7, 8, 9 |
| c | Dados lidos vão para o **localStorage**; sem resposta do servidor, usar o cache | 10 |
| d | Servidor **persiste** em arquivo ou banco | 2, 3 |
| e | Campos obrigatórios validados **no cliente e no servidor** | 4, 8 |
| f | Servidor HTTP é um **projeto distinto** do cliente web | 6 |

**Campos de um registro**

| Campo | Obrigatório? |
|-------|--------------|
| Nome, CPF e e-mail do cliente | Sim |
| Valor da dívida | Sim |
| Objeto da dívida (descrição) | Sim |
| Situação: Pendente ou Pago | Sim |
| CEP, número da casa/apartamento, complemento | Não |
| Número do processo judicial | Não |
| Comprovante em PDF | Não |

---

## Onde o projeto está hoje

**Tecnologias:** Python 3.15, FastAPI, Pydantic, SQLAlchemy e SQLite no servidor; HTML, CSS e JavaScript puro no cliente.

| Arquivo | Estado | O que observar |
|---------|--------|----------------|
| `frontend/index.html` | Formulário e tabela prontos | Caminhos começam com `/static/` |
| `frontend/style.css` | Pronto | Já tem classes para o JavaScript usar (`.status-badge`, `.btn-delete`) |
| `frontend/script.js` | **Vazio** | Toda a lógica do cliente falta |
| `backend/main.py` | Rotas de exemplo | Só devolvem mensagens fixas ou a página; há rota repetida |
| `backend/models.py` | **Não carrega** | Lança erro ao ser importado |
| `backend/schemas.py` | Carrega, mas valida pouco | Aceita nome e CPF vazios |
| `backend/dependencies.py` | Depende do `models.py` | O import só funciona a partir de uma pasta específica |
| `backend/database/data.db` | Tabelas vazias | A estrutura é **diferente** da descrita no `models.py` atual |
| `debt_context.json` | Exemplo de um registro | Nomes em português; os schemas usam inglês |

Esses problemas foram confirmados executando o código. Você vai investigar e resolver cada um.

---

## Passo 0 — Preparar o ambiente

🎯 **Objetivo:** conseguir rodar o servidor e saber repetir isso em outro computador (o do professor, por exemplo).

📚 **Conceitos:** ambiente virtual, gerenciamento de dependências, servidor de desenvolvimento, controle de versão.

📍 **Onde:** raiz do projeto.

✅ **Tarefas**

- [x] Ativar o `.venv` no terminal.
- [x] Descobrir o que é o `uvicorn` e subir o servidor com recarga automática.
- [x] Abrir no navegador o endereço do servidor e depois `/docs`.
- [x] Criar um arquivo que liste as dependências do projeto.

🤔 **Pense:** por que o `.venv` não vai para o Git? Como outra pessoa recria o ambiente?

<details><summary>Dica 1</summary>

No PowerShell, o script de ativação fica em `.venv\Scripts\`.
</details>

<details><summary>Dica 2</summary>

O `uvicorn` recebe o alvo no formato `modulo:variavel`. O ponto de onde você executa o comando muda o nome do módulo. Teste da raiz e de dentro de `backend/` e compare os erros. Você vai resolver isso no passo 2.
</details>

<details><summary>Dica 3</summary>

Procure por `pip freeze`.
</details>

🔗 **Materiais**
- [venv — documentação do Python](https://docs.python.org/pt-br/3/library/venv.html)
- [FastAPI: primeiros passos](https://fastapi.tiangolo.com/pt/tutorial/first-steps/)
- [pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/)

✔ **Pronto quando:** a página `/docs` abre e você sabe explicar o comando usado.

---

## Passo 1 — Entender HTTP e REST e desenhar a API

🎯 **Objetivo:** decidir **no papel** como cliente e servidor vão conversar, antes de programar.

📚 **Conceitos:** arquitetura cliente-servidor, protocolo HTTP, requisição e resposta, verbos (métodos), códigos de status, cabeçalhos, **REST**, recurso, URI, representação em **JSON**, parâmetro de rota, *statelessness* (ausência de estado), idempotência, **contrato de API**.

✅ **Tarefas**

- [ ] Estudar os materiais abaixo.
- [ ] Preencher a tabela do contrato:

| Operação | Método | URL | O que o cliente envia | Status de sucesso | O que o servidor devolve | Status de erro |
|----------|--------|-----|------------------------|-------------------|--------------------------|----------------|
| Listar | GET | /debts | nada | 200 | lista de dívidas | 500 |
| Cadastrar | POST | /debts | JSON da dívida | 201 (created) | dívida criada, com seu id | 422 (dados inválidos) |
| Excluir | DELETE | /debts/{id} | o id |204 (certo mas sem conteudo pra retornar) | nada | 404 |

- [ ] Comparar o `debt_context.json` com o `schemas.py` e escolher **um único** formato de JSON.

🤔 **Pense**
- A URL deve ter um verbo (`/criarDivida`) ou um substantivo? Por quê?
- Como o servidor sabe **qual** dívida excluir?
- Cliente e dívida serão cadastrados em **uma** requisição ou em **duas**? Hoje o `DebtSchema` pede um `client_id`, mas quem cria esse cliente?
- Os nomes dos campos serão em português ou inglês?
- A situação será gravada como `Pending`/`Paid` ou `Pendente`/`Pago`? O que o usuário vai ler na tela? O enunciado usa os termos em português.

<details><summary>Dica 1</summary>

O formulário é um só. Pense qual das duas opções deixa o cliente web mais simples e o que acontece se a primeira de duas requisições funcionar e a segunda falhar.
</details>

<details><summary>Dica 2</summary>

O `debt_context.json` já mostra objetos aninhados. Veja como o FastAPI trata isso em "Corpo - Modelos aninhados" (link no passo 4).
</details>

🔗 **Materiais**
- [MDN: visão geral do HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/Overview)
- [MDN: métodos HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Methods)
- [MDN: códigos de status](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status)
- [MDN: cliente-servidor](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-Server_overview)
- [MDN: o que é REST](https://developer.mozilla.org/pt-BR/docs/Glossary/REST) e [idempotência](https://developer.mozilla.org/pt-BR/docs/Glossary/Idempotent)
- [REST API Tutorial](https://restfulapi.net/) e [como nomear recursos](https://restfulapi.net/resource-naming/) (inglês)
- [MDN: trabalhando com JSON](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Scripting/JSON)

✔ **Pronto quando:** a tabela está completa e você consegue justificar cada escolha. Ela é seu mapa para os próximos passos.

---

## Passo 2 — Fazer o backend carregar sem erros

🎯 **Objetivo:** importar todos os módulos sem erro e criar o banco a partir do código.

📚 **Conceitos:** módulos e imports em Python, leitura de *traceback*, **ORM** (mapeamento objeto-relacional), criação de esquema (*metadata*), caminho relativo × absoluto.

📍 **Onde:** `models.py`, `dependencies.py`, `main.py`.

✅ **Tarefas**

- [ ] Dentro de `backend/`, importar o `models` pelo Python e ler o erro **de baixo para cima**.
- [ ] Corrigir um erro por vez até o import funcionar.
- [ ] Forçar o SQLAlchemy a montar os relacionamentos (há um segundo erro escondido, que só aparece nessa hora).
- [ ] Escolher **de qual pasta** o projeto será executado e fazer imports, caminho do banco e caminho de arquivos funcionarem a partir dela.
- [ ] Fazer o código criar as tabelas quando elas não existirem.

🤔 **Pense:** o que acontece com `sqlite:///backend/database/data.db` se você rodar de dentro de `backend/`?

<details><summary>Dica 1 (primeiro erro)</summary>

O erro diz que um nome não existe no pacote `sqlalchemy`. Consulte a lista de tipos de coluna: como se chama o tipo para números com casas decimais exatas?
</details>

<details><summary>Dica 2 (segundo erro)</summary>

`relationship()` recebe o nome da classe em texto. Compare letra por letra com o nome da classe. Para provocar o erro, procure `configure_mappers` ou crie um objeto `Client`.
</details>

<details><summary>Dica 3 (caminhos)</summary>

Pesquise como montar um caminho a partir da localização do próprio arquivo (`__file__` e `pathlib`).
</details>

<details><summary>Dica 4 (tabelas)</summary>

Procure `create_all` na documentação de *MetaData*.
</details>

🔗 **Materiais**
- [Python: erros e exceções](https://docs.python.org/pt-br/3/tutorial/errors.html)
- [Python: módulos](https://docs.python.org/pt-br/3/tutorial/modules.html)
- [SQLAlchemy ORM: início rápido](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [SQLAlchemy: tipos de coluna](https://docs.sqlalchemy.org/en/20/core/type_basics.html)
- [SQLAlchemy: MetaData](https://docs.sqlalchemy.org/en/20/core/metadata.html)

✔ **Pronto quando:** o servidor sobe, todos os módulos importam e, usando um arquivo de banco novo, as tabelas são criadas sozinhas.

---

## Passo 3 — Completar a modelagem e a persistência

🎯 **Objetivo:** o banco guardar **todos** os campos do enunciado.

📚 **Conceitos:** modelo entidade-relacionamento, **chave primária**, **chave estrangeira**, cardinalidade (1:1 e 1:N), restrições (`nullable`, `unique`), **sessão** e **transação** (*commit*, *rollback*), cascata, persistência em memória secundária, injeção de dependência.

📍 **Onde:** `models.py`, `dependencies.py`.

✅ **Tarefas**

- [ ] Desenhar as três tabelas e as ligações entre elas.
- [ ] Conferir campo a campo contra o enunciado. O que falta na classe `Debt`?
- [ ] Decidir o que é `nullable=False` e o que é opcional.
- [ ] Declarar os relacionamentos nos lados que você precisar consultar.
- [ ] Alinhar o banco com o código.
- [ ] Entender cada linha do `get_session`.

🤔 **Pense**
- Um cliente pode ter várias dívidas? Se o mesmo CPF for cadastrado de novo, você cria outro cliente ou reaproveita?
- Ao excluir uma dívida, o cliente e o endereço devem ser excluídos?
- Por que não usar `float` para dinheiro? Teste `0.1 + 0.2` no Python.
- O campo `context` representa a situação. Esse nome é claro?

<details><summary>Dica 1</summary>

Abra o `data.db` com o DB Browser for SQLite e compare as colunas com o `models.py`. Veja se há alterações não salvas no editor ou campos que ficaram para trás.
</details>

<details><summary>Dica 2</summary>

`create_all` **não altera** tabela que já existe. Como o banco está vazio, recriá-lo é a solução simples.
</details>

<details><summary>Dica 3</summary>

O SQLite pode avisar que não trata `Decimal` nativamente, e por padrão não verifica chaves estrangeiras. Leia sobre isso antes de se assustar.
</details>

🔗 **Materiais**
- [SQLAlchemy: relacionamentos básicos](https://docs.sqlalchemy.org/en/20/orm/basic_relationships.html)
- [SQLAlchemy: sessão](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)
- [SQLAlchemy: cascatas](https://docs.sqlalchemy.org/en/20/orm/cascades.html)
- [SQLAlchemy: chaves estrangeiras no SQLite](https://docs.sqlalchemy.org/en/20/dialects/sqlite.html#foreign-key-support)
- [FastAPI: dependências com yield](https://fastapi.tiangolo.com/pt/tutorial/dependencies/dependencies-with-yield/)
- [DB Browser for SQLite](https://sqlitebrowser.org/)

✔ **Pronto quando:** um script de teste grava cliente, endereço e dívida, e os dados continuam lá ao ler em uma nova execução.

---

## Passo 4 — Validar os dados no servidor

🎯 **Objetivo:** o servidor recusar dados inválidos, **mesmo que o cliente web não exista**.

📚 **Conceitos:** **validação no servidor**, *schema*, **DTO** (objeto de transferência de dados), serialização e desserialização, modelo de entrada × modelo de saída, status **422**.

📍 **Onde:** `schemas.py`.

✅ **Tarefas**

- [ ] Testar os casos abaixo e anotar o que **deveria** falhar, mas passa:
  - nome `""` e CPF `""`
  - CPF `"abc"`
  - descrição `"   "`
  - valor `-5`, `0` e `10.999`
  - situação `"Talvez"`
- [ ] Fechar cada brecha.
- [ ] Incluir os campos que ainda não existem nos schemas.
- [ ] Ajustar a entrada ao formato escolhido no passo 1.
- [ ] Criar o schema de **resposta** (o que o GET devolve, incluindo o `id`).

🤔 **Pense**
- Por que o modelo do banco e o schema da API são coisas separadas?
- O usuário digita `123.456.789-00`. Você guarda com ou sem pontuação?
- Validar os dígitos verificadores do CPF é um extra. O mínimo é garantir presença e formato.

<details><summary>Dica 1</summary>

Procure no Pydantic as restrições de `Field` para tamanho mínimo e casas decimais, e como remover espaços das pontas de um texto.
</details>

<details><summary>Dica 2</summary>

Para a regra do CPF, procure `field_validator`.
</details>

<details><summary>Dica 3</summary>

`ClientSchema` usa `AddressSchema` antes de ela ser declarada. Funciona no Python 3.14 ou mais novo, mas quebra em versões antigas. Qual é a ordem mais segura?
</details>

<details><summary>Dica 4</summary>

Para o schema ler direto de um objeto do SQLAlchemy, procure `from_attributes`. Depois observe: o valor sai no JSON como número ou como texto?
</details>

🔗 **Materiais**
- [Pydantic: modelos](https://docs.pydantic.dev/latest/concepts/models/), [campos](https://docs.pydantic.dev/latest/concepts/fields/) e [validadores](https://docs.pydantic.dev/latest/concepts/validators/)
- [FastAPI: corpo da requisição](https://fastapi.tiangolo.com/pt/tutorial/body/)
- [FastAPI: modelos aninhados](https://fastapi.tiangolo.com/pt/tutorial/body-nested-models/)
- [FastAPI: modelo de resposta](https://fastapi.tiangolo.com/pt/tutorial/response-model/)
- [CPF na Wikipédia](https://pt.wikipedia.org/wiki/Cadastro_de_Pessoas_F%C3%ADsicas)

✔ **Pronto quando:** todos os casos inválidos são recusados e um caso válido passa.

---

## Passo 5 — Implementar GET, POST e DELETE

🎯 **Objetivo:** ter a API REST funcionando e testada **sem** depender do frontend.

📚 **Conceitos:** **endpoint**, roteamento, *path parameter*, corpo da requisição, **CRUD** (aqui só C, R e D), status **200**, **201**, **204**, **404**, **422**, tratamento de exceções, documentação interativa (**OpenAPI/Swagger**).

📍 **Onde:** `main.py`.

✅ **Tarefas** — nesta ordem:

- [ ] Descobrir por que a segunda rota `GET "/"` nunca é executada.
- [ ] Ajustar as rotas conforme o seu contrato.
- [ ] **GET:** devolver as dívidas do banco com os dados do cliente. Lista vazia é `[]`.
- [ ] **POST:** validar, gravar e devolver o registro criado.
- [ ] **DELETE:** excluir pelo id e responder adequadamente quando o id não existir.
- [ ] Testar tudo pelo `/docs`.

🤔 **Pense**
- Qual status indica "criei algo novo"?
- Se o DELETE responder sem corpo, o que muda no JavaScript? E o enunciado, que pede retornos em JSON?
- Se der erro no meio da gravação, o cliente pode ficar salvo sem a dívida?

<details><summary>Dica 1</summary>

A rota recebe a sessão do banco com `Depends`.
</details>

<details><summary>Dica 2</summary>

Para o "não encontrado", procure `HTTPException`.
</details>

<details><summary>Dica 3</summary>

Faça um único `commit` ao final, depois de adicionar todos os objetos relacionados.
</details>

🔗 **Materiais**
- [FastAPI: parâmetros de rota](https://fastapi.tiangolo.com/pt/tutorial/path-params/)
- [FastAPI: status de resposta](https://fastapi.tiangolo.com/pt/tutorial/response-status-code/)
- [FastAPI: tratamento de erros](https://fastapi.tiangolo.com/pt/tutorial/handling-errors/)
- [FastAPI: bancos de dados SQL](https://fastapi.tiangolo.com/pt/tutorial/sql-databases/) — usa SQLModel, mas a ideia de sessão é a mesma
- [MDN: CRUD](https://developer.mozilla.org/pt-BR/docs/Glossary/CRUD)

✔ **Pronto quando:** cadastrar, listar, excluir, listar de novo e reiniciar o servidor dão os resultados esperados.

---

## Passo 6 — Separar cliente e servidor (e entender CORS)

🎯 **Objetivo:** atender ao requisito f: dois projetos que rodam separadamente.

📚 **Conceitos:** separação de responsabilidades, arquivos estáticos, **origem** (protocolo + domínio + porta), **política de mesma origem**, **CORS**, requisição *preflight* (`OPTIONS`).

📍 **Onde:** `main.py`, `index.html`.

✅ **Tarefas**

- [ ] Retirar do servidor a responsabilidade de entregar HTML, CSS e JS.
- [ ] Ajustar os caminhos no `index.html`.
- [ ] Servir o `frontend/` por outro servidor, em **outra porta**.
- [ ] Fazer um `fetch` de teste pelo console do navegador e **ler o erro**.
- [ ] Autorizar no servidor somente a origem do seu frontend.

🤔 **Pense:** quem bloqueia a leitura da resposta, o servidor ou o navegador? `localhost` e `127.0.0.1` são a mesma origem?

<details><summary>Dica 1</summary>

O próprio Python tem um servidor de arquivos estáticos pronto.
</details>

<details><summary>Dica 2</summary>

Não abra o `index.html` com duplo clique (`file://`): a origem fica diferente do que você espera.
</details>

<details><summary>Dica 3</summary>

No FastAPI, procure `CORSMiddleware`.
</details>

🔗 **Materiais**
- [MDN: CORS](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/CORS)
- [FastAPI: CORS](https://fastapi.tiangolo.com/pt/tutorial/cors/)
- [Python: http.server](https://docs.python.org/pt-br/3/library/http.server.html)

✔ **Pronto quando:** há dois terminais, duas portas, e o frontend recebe JSON da API sem erro no console.

---

## Passo 7 — Listar as dívidas na tela

🎯 **Objetivo:** ao abrir a página, a tabela mostrar os dados do servidor.

📚 **Conceitos:** **programação assíncrona**, *Promise*, `async`/`await`, **Fetch API**, consumo de serviço web, **manipulação do DOM**, `try/catch`, **XSS**.

📍 **Onde:** `script.js`.

✅ **Tarefas**

- [ ] Guardar o endereço da API em uma constante.
- [ ] Criar uma função que **busca** os dados e outra que **desenha** a tabela. Essa separação vai ajudar no passo 10.
- [ ] Criar uma linha por dívida, com selo de situação e botão de excluir.
- [ ] Formatar o valor em reais.
- [ ] Mostrar uma mensagem se algo der errado.

🤔 **Pense**
- O `fetch` rejeita a *Promise* quando o servidor responde 404 ou 500?
- O que acontece se alguém cadastrar o nome `<img src=x onerror=alert(1)>`?
- Com a lista vazia, a frase "No debts registered yet" aparece? Se não, investigue o seletor CSS `:empty`.

<details><summary>Dica 1</summary>

Verifique `response.ok` antes de usar o JSON.
</details>

<details><summary>Dica 2</summary>

Para colocar texto do usuário na página, prefira `textContent` a `innerHTML`.
</details>

<details><summary>Dica 3</summary>

Procure `Intl.NumberFormat` para moeda. Para o `:empty`, olhe o que existe entre as tags do `tbody` no HTML.
</details>

🔗 **Materiais**
- [MDN: JavaScript assíncrono](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Extensions/Async_JS)
- [MDN: usando Fetch](https://developer.mozilla.org/pt-BR/docs/Web/API/Fetch_API/Using_Fetch)
- javascript.info (inglês): [async/await](https://javascript.info/async-await), [fetch](https://javascript.info/fetch) e [try...catch](https://javascript.info/try-catch)
- [MDN: manipulação do DOM](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Scripting/DOM_scripting)
- [MDN: textContent](https://developer.mozilla.org/pt-BR/docs/Web/API/Node/textContent) e [OWASP: XSS](https://owasp.org/www-community/attacks/xss/)
- [MDN: seletor :empty](https://developer.mozilla.org/pt-BR/docs/Web/CSS/Reference/Selectors/:empty)
- [Chrome DevTools: aba Network](https://developer.chrome.com/docs/devtools/network)

✔ **Pronto quando:** um registro criado pelo `/docs` aparece na tabela ao recarregar a página.

---

## Passo 8 — Cadastrar pelo formulário

🎯 **Objetivo:** enviar um POST sem recarregar a página, validando antes de enviar.

📚 **Conceitos:** **eventos**, `preventDefault`, leitura de formulário, **validação no cliente**, serialização com `JSON.stringify`, cabeçalho `Content-Type`.

📍 **Onde:** `script.js`, `index.html`.

✅ **Tarefas**

- [ ] Interceptar o envio do formulário.
- [ ] Montar o objeto exatamente no formato do contrato.
- [ ] Validar os obrigatórios no JavaScript (só o `required` do HTML não cobre tudo).
- [ ] Enviar o POST.
- [ ] No sucesso: limpar o formulário e atualizar a lista.
- [ ] No erro: mostrar uma mensagem compreensível, sem apagar o que foi digitado.

🤔 **Pense**
- Qual é o tipo de `input.value` em um campo numérico?
- Campo opcional vazio deve ir como `""`, `null` ou não ir?
- Se a validação existe no cliente, por que repetir no servidor?
- O que acontece com dois cliques rápidos no botão?

<details><summary>Dica 1</summary>

O evento que interessa é o `submit` do formulário, não o clique no botão.
</details>

<details><summary>Dica 2</summary>

Digite só espaços em um campo obrigatório e veja se o HTML barra.
</details>

<details><summary>Dica 3</summary>

Olhe na aba Network o corpo enviado e a resposta 422: ela diz qual campo falhou.
</details>

🔗 **Materiais**
- [MDN: eventos](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Scripting/Events)
- [MDN: validação de formulários](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [MDN: FormData](https://developer.mozilla.org/pt-BR/docs/Web/API/FormData)

✔ **Pronto quando:** dados válidos aparecem na tabela, e dados inválidos são barrados no cliente **e** no servidor (teste o servidor pelo `/docs`).

---

## Passo 9 — Excluir uma dívida

🎯 **Objetivo:** o botão da linha apagar o registro certo.

📚 **Conceitos:** método **DELETE**, identificação de recurso por URL, **delegação de eventos**, atributos `data-*`, confirmação de ação destrutiva.

📍 **Onde:** `script.js`.

✅ **Tarefas**

- [ ] Guardar o id da dívida no botão.
- [ ] Pedir confirmação.
- [ ] Enviar o DELETE.
- [ ] Atualizar a tabela somente depois do sucesso.
- [ ] Tratar id inexistente e servidor fora do ar.

🤔 **Pense:** as linhas são criadas depois que a página carrega. Onde registrar o evento de clique?

<details><summary>Dica</summary>

Um único *listener* no `tbody` pode atender todos os botões. Procure `closest` e `dataset`.
</details>

🔗 **Materiais**
- [javascript.info: delegação de eventos](https://javascript.info/event-delegation) (inglês)
- [MDN: métodos HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Methods)

✔ **Pronto quando:** o registro some da tela e continua ausente depois de recarregar.

---

## Passo 10 — Cache com localStorage

🎯 **Objetivo:** com a API desligada, a lista continuar aparecendo.

📚 **Conceitos:** **armazenamento web**, **cache**, *fallback* (plano B), `JSON.stringify`/`JSON.parse`, tempo limite de requisição, dados desatualizados.

📍 **Onde:** `script.js`.

✅ **Tarefas**

- [ ] Depois de cada leitura **bem-sucedida**, salvar os dados no `localStorage`.
- [ ] Se o servidor não responder, desenhar a tabela com os dados salvos.
- [ ] Avisar na tela que os dados vêm do cache.
- [ ] Tratar o caso sem cache nenhum (primeira visita).
- [ ] Definir um tempo limite para o servidor que demora demais.

🤔 **Pense**
- Por que o `localStorage` só aceita texto?
- Uma resposta de erro pode substituir um cache bom?
- Excluir ou cadastrar sem servidor precisa funcionar? O enunciado pede o uso do cache quando o servidor não responde; para essas ações, uma mensagem clara costuma bastar.

<details><summary>Dica 1</summary>

O `catch` da busca é o lugar natural do *fallback*. A função de desenhar a tabela do passo 7 serve para os dois caminhos.
</details>

<details><summary>Dica 2</summary>

Procure `AbortSignal.timeout`.
</details>

<details><summary>Dica 3</summary>

Nas ferramentas do navegador, a aba *Application* mostra o que está salvo.
</details>

🔗 **Materiais**
- [MDN: localStorage](https://developer.mozilla.org/pt-BR/docs/Web/API/Window/localStorage)
- [javascript.info: localStorage](https://javascript.info/localstorage) (inglês)
- [MDN: AbortSignal.timeout](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static) (inglês)

✔ **Pronto quando:** com a lista carregada, você desliga a API, recarrega a página (o servidor do frontend continua ligado) e os dados aparecem com o aviso.

---

## Passo 11 — Comprovante em PDF

🎯 **Objetivo:** enviar e guardar um PDF opcional.

📚 **Conceitos:** **upload de arquivos**, `multipart/form-data`, tipo **MIME**, armazenamento de arquivo (disco × banco), codificação Base64.

📍 **Onde:** os dois projetos.

✅ **Tarefas**

- [ ] Escolher a estratégia e atualizar o contrato do passo 1:

| Estratégia | Vantagem | Custo |
|------------|----------|-------|
| Um POST em `multipart/form-data` com tudo | Uma só requisição | Muda o jeito de receber e validar os dados |
| Um segundo endpoint só para o arquivo | O POST em JSON continua igual | Duas requisições; a segunda pode falhar |
| PDF em Base64 dentro do JSON | Tudo continua em JSON | Envio maior; é preciso converter |

- [ ] Garantir que o cadastro **sem** arquivo continue funcionando.
- [ ] Recusar no servidor o que não for PDF.
- [ ] Guardar o arquivo (ou o caminho dele) e indicar na lista que há comprovante.

🤔 **Pense**
- O `accept="application/pdf"` do HTML protege o servidor?
- É seguro usar o nome enviado pelo usuário como nome do arquivo no disco?
- Baixar o PDF não é pedido no enunciado. Se for fazer, a resposta será um arquivo e não JSON: confirme com o professor.

<details><summary>Dica 1</summary>

Com `FormData` no `fetch`, **não** defina o `Content-Type` na mão. Descubra o motivo na aba Network.
</details>

<details><summary>Dica 2</summary>

O pacote `python-multipart`, necessário para uploads, já está no seu `.venv`.
</details>

<details><summary>Dica 3</summary>

A extensão e o tipo informado pelo navegador podem mentir. Pesquise com que bytes todo arquivo PDF começa.
</details>

🔗 **Materiais**
- [FastAPI: envio de arquivos](https://fastapi.tiangolo.com/pt/tutorial/request-files/)
- [FastAPI: formulários e arquivos](https://fastapi.tiangolo.com/pt/tutorial/request-forms-and-files/)
- [javascript.info: FormData](https://javascript.info/formdata) (inglês)

✔ **Pronto quando:** cadastros com e sem PDF funcionam, e um `.txt` renomeado para `.pdf` é recusado.

---

## Passo 12 — Revisão e apresentação

### Checklist final

- [ ] POST, GET e DELETE funcionam pela tela.
- [ ] Todos os campos do enunciado são salvos.
- [ ] Obrigatórios validados no cliente **e** no servidor.
- [ ] Respostas de dados em JSON, requisições assíncronas.
- [ ] Cache funciona com a API desligada.
- [ ] Dados sobrevivem ao reinício do servidor.
- [ ] Frontend e backend rodam separadamente.
- [ ] Console do navegador sem erros inesperados.
- [ ] Um `README.md` explica como instalar e rodar os dois projetos.
- [ ] Alguém consegue rodar do zero seguindo só o README.

### Roteiro de demonstração

1. Subir a API e o frontend.
2. Tentar cadastrar dados inválidos.
3. Cadastrar uma dívida válida e mostrar a requisição na aba Network.
4. Reiniciar a API e listar.
5. Desligar a API e mostrar o cache.
6. Religar e excluir.

### Perguntas que o professor pode fazer

Responda com suas palavras, sem consultar:

1. O que torna uma API RESTful?
2. Qual a diferença entre GET, POST e DELETE? Quais são idempotentes?
3. O que significam 200, 201, 404 e 422?
4. O que quer dizer "consumir de forma assíncrona"?
5. Por que validar nos dois lados?
6. O que é CORS e por que você precisou dele?
7. Qual a diferença entre o `localStorage` e o banco de dados?
8. Qual a diferença entre um *model* do SQLAlchemy e um *schema* do Pydantic?

---

## Git: como os commits foram feitos

📚 **Conceitos:** repositório, área de *staging*, *commit*, histórico, `.gitignore`, **Conventional Commits**.

O repositório foi criado com **um commit por arquivo**, para registrar o ponto de partida. O código foi versionado **como estava**, inclusive com os erros: assim você compara o antes e o depois.

O ciclo usado em cada arquivo:

```bash
git status                      # o que mudou?
git add caminho/do/arquivo      # escolhe o que entra no próximo commit
git diff --staged               # revisa antes de gravar
git commit -m "tipo: resumo"    # grava no histórico
```

Antes do primeiro arquivo, o repositório foi criado com `git init -b main`.

Prefixos usados nas mensagens:

| Prefixo | Uso |
|---------|-----|
| `feat` | funcionalidade |
| `fix` | correção de erro |
| `docs` | documentação |
| `style` | formatação do código, sem mudar o comportamento |
| `chore` | configuração e manutenção |

Atenção: `style` não é para CSS novo. Um arquivo de estilos que acrescenta aparência à página é `feat`.

Para explorar o histórico:

```bash
git log --oneline               # resumo
git log                         # mensagens completas, com a explicação
git log -p backend/models.py    # mudanças de um arquivo
git show HEAD                   # último commit
```

Ficaram **fora** do Git, pelo `.gitignore`: o `.venv/`, o PDF do enunciado e as pastas `__pycache__/` (geradas automaticamente pelo Python).

O `data.db` foi versionado junto com os demais arquivos e está sem registros. Em geral, bancos de dados **não** vão para o Git, ainda mais com CPF e e-mail dentro. Depois que o código souber recriar o banco (passo 2), pesquise `git rm --cached` e tire-o do versionamento **antes** de gravar dados nele.

**Daqui para frente:** faça um commit ao fim de cada passo (ou menor), com uma mensagem que diga o que mudou.

🔗 **Materiais**
- [Livro Pro Git (português)](https://git-scm.com/book/pt-br/v2) — capítulos 1 e 2
- [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/)
- [gitignore](https://git-scm.com/docs/gitignore)
