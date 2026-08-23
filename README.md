API Connect
Objetivo

A API Connect é uma API REST desenvolvida para realizar o gerenciamento básico de usuários. O sistema permite consultar todos os usuários cadastrados, cadastrar novos usuários e buscar um usuário específico pelo seu ID.

A aplicação foi desenvolvida como um MVP (Minimum Viable Product), utilizando uma estrutura simples e organizada, com separação entre rotas, controladores e dados.

Tecnologias utilizadas
Python
Flask
JSON
Git
GitHub
Estrutura do projeto
api-connect/
├── app.py
├── README.md
├── .gitignore
├── controllers/
│   └── user_controller.py
├── routes/
│   └── user_routes.py
└── data/
    └── users.json
Como executar localmente
1. Clonar o repositório
git clone URL_DO_REPOSITORIO
2. Entrar na pasta do projeto
cd api-connect
3. Instalar o Flask

Caso o Flask ainda não esteja instalado, execute:

pip install flask
4. Executar a aplicação
python app.py

A API será iniciada localmente e poderá ser acessada em:

http://127.0.0.1:5000
Endpoints
1. Verificar funcionamento da API

GET /

Retorna uma mensagem informando que a API está funcionando.

Exemplo de requisição:

GET http://127.0.0.1:5000/

Resposta:

{
    "message": "API Connect está funcionando!"
}
2. Listar todos os usuários

GET /users

Retorna todos os usuários cadastrados no sistema.

Exemplo de requisição:

GET http://127.0.0.1:5000/users

Resposta:

{
    "data": [
        {
            "id": 1,
            "name": "João Silva",
            "email": "joao@email.com"
        }
    ]
}
3. Criar um novo usuário

POST /users

Cadastra um novo usuário.

O corpo da requisição deve conter os campos name e email.

Exemplo de requisição:

POST http://127.0.0.1:5000/users
Content-Type: application/json

Corpo da requisição:

{
    "name": "Maria Silva",
    "email": "maria@email.com"
}

Resposta:

{
    "data": {
        "id": 2,
        "name": "Maria Silva",
        "email": "maria@email.com"
    }
}

O endpoint retorna o status HTTP 201 (Created) quando o usuário é criado com sucesso.

4. Buscar usuário por ID

GET /users/<id>

Busca um usuário específico utilizando seu ID.

Exemplo de requisição:

GET http://127.0.0.1:5000/users/1

Resposta:

{
    "data": {
        "id": 1,
        "name": "João Silva",
        "email": "joao@email.com"
    }
}

Caso o usuário não seja encontrado, a API retorna o status 404 (Not Found).

Exemplo de resposta de erro:

{
    "error": "Usuário não encontrado."
}
Códigos de status utilizados
Código	Descrição
200	Requisição realizada com sucesso
201	Usuário criado com sucesso
400	Dados da requisição inválidos ou incompletos
404	Usuário não encontrado
Observações

Os dados dos usuários são armazenados localmente no arquivo data/users.json. A aplicação utiliza uma estrutura simples de persistência adequada ao objetivo de um MVP.

O projeto utiliza Git para controle de versão e GitHub para armazenamento e compartilhamento do código-fonte.