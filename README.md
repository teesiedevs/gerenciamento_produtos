# 📦 API REST de Gerenciamento de Produtos

API REST desenvolvida com **Python e Flask** para realizar operações de gerenciamento de produtos, permitindo cadastrar, consultar, atualizar e excluir registros por meio de requisições HTTP.

O projeto utiliza um arquivo JSON para armazenamento local dos dados, sem necessidade de um banco de dados externo.

Desenvolvido com o objetivo de praticar conceitos fundamentais de desenvolvimento Back-end, construção de APIs REST, manipulação de dados JSON, validação de entradas e utilização dos métodos HTTP.

## 🚀 Funcionalidades

- **Cadastro de produtos:** registra produtos com nome, preço e categoria.
- **Consulta de produtos:** retorna todos os produtos cadastrados.
- **Consulta por ID:** localiza um produto específico utilizando seu identificador.
- **Atualização de produtos:** modifica as informações de um produto por meio do nome.
- **Exclusão de produtos:** remove um produto utilizando seu ID.
- **Validação de dados:** verifica o formato e os campos obrigatórios das requisições.
- **Tratamento de erros:** retorna mensagens e códigos de status HTTP conforme o resultado das operações.
- **Armazenamento local:** utiliza um arquivo JSON para persistir os dados.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **Flask:** microframework utilizado para construção da API.
- **JSON:** formato utilizado para troca e armazenamento de dados.
- **Postman:** ferramenta utilizada para testar as requisições HTTP.

## 📁 Estrutura do projeto

```text
gerenciamento-produtos/
│
├── app.py
├── produtos.json
└── README.md
```

## ⚙️ Instalação e execução

**1. Clone o repositório**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Acesse a pasta do projeto**

```bash
cd gerenciamento-produtos
```

**3. Crie um ambiente virtual**

```bash
python -m venv .venv
```

**4. Ative o ambiente virtual**

Windows:

```bash
.venv\Scripts\activate
```

**5. Instale o Flask**

```bash
pip install flask
```

**6. Execute a aplicação**

```bash
python app.py
```

Após a execução, a API estará disponível em:

```text
http://127.0.0.1:5000
```

## 📡 Endpoints disponíveis

| Método HTTP | Endpoint | Descrição |
|---|---|---|
| POST | `/produtos` | Cadastrar um produto |
| GET | `/produtos` | Consultar todos os produtos |
| PUT | `/produtos` | Atualizar um produto pelo nome |
| GET | `/produtos/<id>` | Consultar um produto pelo ID |
| DELETE | `/produtos/<id>` | Excluir um produto pelo ID |

## 📝 Exemplo de requisição

**Cadastrar um produto**

Método: `POST`

Endpoint:

```text
http://127.0.0.1:5000/produtos
```

Corpo da requisição (JSON):

```json
{
    "nome": "Teclado",
    "preco": 120.50,
    "categoria": "Periféricos"
}
```

Resposta esperada:

```json
{
    "id": "1",
    "nome": "Teclado",
    "preco": 120.5,
    "categoria": "Periféricos"
}
```

Código de status: `201 Created`

## 📌 Aprendizados

Durante o desenvolvimento deste projeto, foram praticados conceitos importantes de Back-end:

- Criação e organização de rotas com Flask.
- Utilização dos métodos HTTP.
- Recebimento e envio de dados JSON.
- Manipulação de arquivos JSON com Python.
- Validação de dados recebidos pela API.
- Tratamento de erros e utilização de códigos de status HTTP.
- Implementação das operações CRUD (Create, Read, Update e Delete).

## 🔮 Melhorias futuras

- Implementar persistência de dados utilizando SQLite ou PostgreSQL.
- Aprimorar as validações de entrada.
- Implementar atualização de produtos utilizando ID.
- Organizar a aplicação em módulos e funções separados.
- Adicionar testes automatizados.

---

**Projeto desenvolvido para fins de estudo e evolução em desenvolvimento Back-end.**
