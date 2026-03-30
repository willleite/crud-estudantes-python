const API = "http://localhost:8000/students";

// 🔄 Carregar estudantes
async function loadStudents() {
    const res = await fetch(API);
    const data = await res.json();

    const lista = document.getElementById("lista");
    lista.innerHTML = "";

    data.forEach(s => {
        lista.innerHTML += `
            <tr>
                <td>${s.id}</td>
                <td>${s.nome}</td>
                <td>${s.idade}</td>
                <td>${s.curso}</td>
                <td>
                    <button onclick='editStudent(${s.id}, ${JSON.stringify(s.nome)}, ${s.idade}, ${JSON.stringify(s.curso)})'>
                        Editar
                    </button>
                    <button onclick="deleteStudent(${s.id})">
                        Excluir
                    </button>
                </td>
            </tr>
        `;
    });
}

// 💬 Mensagem rápida
function showMessage(text) {
    const msg = document.getElementById("msg");
    msg.innerText = text;
    setTimeout(() => msg.innerText = "", 2000);
}

// 🧹 Reset do formulário
function resetForm() {
    document.getElementById("form").reset();
    document.getElementById("id").value = "";
    document.getElementById("form-title").innerText = "Novo Estudante";
}

// ❌ Cancelar edição
function cancelEdit() {
    resetForm();
    showMessage("Edição cancelada");
}

// 🗑️ Deletar
async function deleteStudent(id) {
    if (!confirm("Tem certeza que deseja excluir?")) return;

    await fetch(`${API}/${id}`, { method: 'DELETE' });

    showMessage("Excluído com sucesso");
    resetForm();
    loadStudents();
}

// ✏️ Editar
function editStudent(id, nome, idade, curso) {
    document.getElementById("id").value = id;
    document.getElementById("nome").value = nome;
    document.getElementById("idade").value = idade;
    document.getElementById("curso").value = curso;

    document.getElementById("form-title").innerText = "Editando Estudante";
}

// 💾 Salvar (POST/PUT)
document.getElementById("form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const id = document.getElementById("id").value;
    const nome = document.getElementById("nome").value;
    const idade = document.getElementById("idade").value;
    const curso = document.getElementById("curso").value;

    if (id) {
        await fetch(`${API}/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nome, idade, curso })
        });
        showMessage("Atualizado com sucesso");
    } else {
        await fetch(API, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nome, idade, curso })
        });
        showMessage("Criado com sucesso");
    }

    resetForm();
    loadStudents();
});

// 🚀 Inicialização
loadStudents();