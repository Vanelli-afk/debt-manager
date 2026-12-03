// Cliente web: conversa com o servidor só por fetch (assíncrono) e JSON.
const API = "http://localhost:8000/debts";   // endereço do servidor
const form = document.getElementById("debt-form");
const list = document.getElementById("debt-list");


// Lê o arquivo PDF escolhido e devolve o conteúdo em base64 (ou null se não houver arquivo).
async function readReceipt() {
    // Passo 1: pega o arquivo do campo
    const file = document.getElementById("receipt").files[0];
    // Passo 2: sem arquivo, não há comprovante
    if (!file) {
        return null;
    }
    // Passo 3: converte o arquivo em texto "data:application/pdf;base64,...."
    return new Promise(function (resolve) {
        const reader = new FileReader();
        reader.onload = function () {
            resolve(reader.result);
        };
        reader.readAsDataURL(file);
    });
}


// Mostra as dívidas na tabela.
function showDebts(debts) {
    // Passo 1: limpa a tabela
    list.innerHTML = "";
    // Passo 2: cria uma linha para cada dívida
    for (const debt of debts) {
        const row = document.createElement("tr");
        const cells = [debt.client.name, debt.client.cpf, "R$ " + debt.debt_amount.toFixed(2), debt.description];
        for (const text of cells) {
            const td = document.createElement("td");
            td.textContent = text;
            row.appendChild(td);
        }

        // Passo 3: coluna da situação, com a cor da classe do CSS
        const statusTd = document.createElement("td");
        const badge = document.createElement("span");
        badge.textContent = debt.status;
        badge.className = "status-badge " + (debt.status === "Paid" ? "status-paid" : "status-pending");
        statusTd.appendChild(badge);
        row.appendChild(statusTd);

        // Passo 4: coluna de ações: link do comprovante (se houver) e botão excluir
        const actionTd = document.createElement("td");
        // Só cria o link se o comprovante for mesmo um PDF (evita links perigosos)
        if (debt.receipt && debt.receipt.startsWith("data:application/pdf;base64,")) {
            const link = document.createElement("a");
            link.href = debt.receipt;
            link.download = "comprovante.pdf";
            link.textContent = "PDF ";
            actionTd.appendChild(link);
        }
        const button = document.createElement("button");
        button.textContent = "Delete";
        button.className = "btn-action btn-delete";
        button.onclick = function () {
            deleteDebt(debt.id);
        };
        actionTd.appendChild(button);
        row.appendChild(actionTd);

        list.appendChild(row);
    }
}


// Busca as dívidas no servidor (GET). Se o servidor não responder, usa o cache do localStorage.
async function loadDebts() {
    try {
        // Passo 1: pede a lista ao servidor
        const response = await fetch(API);
        const debts = await response.json();
        // Passo 2: guarda a lista no localStorage (cache)
        localStorage.setItem("debts", JSON.stringify(debts));
        // Passo 3: mostra na tela
        showDebts(debts);
    } catch (error) {
        // Passo 4: servidor fora do ar -> usa o cache
        const cache = localStorage.getItem("debts");
        showDebts(cache ? JSON.parse(cache) : []);
        alert("Servidor não respondeu. Mostrando os dados salvos no navegador.");
    }
}


// Valida os campos obrigatórios no cliente. Devolve a mensagem de erro, ou "" se estiver tudo certo.
function validate(debt) {
    if (debt.client.name === "") {
        return "Informe o nome.";
    }
    if (debt.client.cpf === "") {
        return "Informe o CPF.";
    }
    if (debt.client.email === "" || !debt.client.email.includes("@")) {
        return "Informe um e-mail válido.";
    }
    if (!(debt.debt_amount > 0)) {
        return "Informe um valor maior que zero.";
    }
    if (debt.description === "") {
        return "Informe a descrição.";
    }
    if (debt.status === "") {
        return "Escolha a situação.";
    }
    return "";
}


// Envia o formulário (POST).
form.addEventListener("submit", async function (event) {
    // Passo 1: impede o envio normal do formulário (que recarregaria a página)
    event.preventDefault();

    // Passo 2: monta o JSON no formato do contrato
    const debt = {
        client: {
            name: document.getElementById("client-name").value.trim(),
            cpf: document.getElementById("client-cpf").value.trim(),
            email: document.getElementById("client-email").value.trim()
        },
        address: {
            zip_code: document.getElementById("zip-code").value,
            address_number: document.getElementById("address-number").value,
            complement: document.getElementById("address-complement").value
        },
        debt_amount: Number(document.getElementById("debt-amount").value),
        description: document.getElementById("debt-description").value.trim(),
        status: document.getElementById("debt-status").value,
        court_case_number: document.getElementById("case-number").value,
        receipt: await readReceipt()
    };

    // Passo 3: valida; se houver erro, avisa e para
    const error = validate(debt);
    if (error !== "") {
        alert(error);
        return;
    }

    // Passo 4: envia ao servidor
    try {
        const response = await fetch(API, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(debt)
        });
        // Passo 5: se o servidor recusou (ex.: 422), avisa
        if (!response.ok) {
            alert("O servidor recusou os dados.");
            return;
        }
        // Passo 6: limpa o formulário e atualiza a lista
        form.reset();
        loadDebts();
    } catch (err) {
        alert("Servidor não respondeu. Tente novamente.");
    }
});


// Exclui uma dívida (DELETE /debts/{id}).
async function deleteDebt(id) {
    // Passo 1: confirma com o usuário
    if (!confirm("Excluir esta dívida?")) {
        return;
    }
    try {
        // Passo 2: pede ao servidor para excluir
        await fetch(API + "/" + id, { method: "DELETE" });
        // Passo 3: atualiza a lista
        loadDebts();
    } catch (err) {
        alert("Servidor não respondeu. Tente novamente.");
    }
}


// Ao abrir a página, carrega a lista.
loadDebts();
