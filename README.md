
📌 Projeto CRUD de Estudantes

Sistema completo com backend em Python puro, banco MySQL e frontend web.

🚀 Tecnologias
    Python
    MySQL
    Docker
    HTML, CSS, JavaScript

📦 Pré-requisitos

Antes de começar, instale:

Docker

Docker Compose

DBeaver (opcional para visualizar banco)

🛠️ Passo a passo COMPLETO

1. Clonar ou criar projeto
    git clone SEU_REPOSITORIO
    cd project

2. Subir containers
    docker-compose up --build

Isso irá:
    Subir o MySQL
    Criar banco "escola"
    Subir backend Python

3. Criar tabela

Acesse o MySQL via DBeaver ou terminal:

CREATE TABLE estudantes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    idade INT,
    curso VARCHAR(100)
);

4. Testar API

Use Postman:

Criar

POST http://localhost:8000/students

Listar

GET http://localhost:8000/students

Atualizar

PUT http://localhost:8000/students/1

Deletar

DELETE http://localhost:8000/students/1

5. Rodar frontend

cd frontend
    python -m http.server 5500

Abra:
    http://localhost:5500

🔄 Funcionalidades
    Criar estudante
    Listar estudantes
    Editar estudante
    Deletar estudante
    Atualização automática

⚠️ Problemas comuns
    Erro: "Table already exists"
    Ignore ou use DROP TABLE antes
    
    API não conecta
    Verifique se Docker está rodando
    
    Frontend não carrega dados
    Verifique URL: http://localhost:8000

💡 Melhorias futuras
    Login com JWT
    React
    Deploy em nuvem
    Upload de foto do aluno

👨‍💻 Autor

Willames Leite