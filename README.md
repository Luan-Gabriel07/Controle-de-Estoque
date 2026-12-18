# 📦 Controle de Estoque

Sistema de controle de estoque desenvolvido em Python, utilizando Streamlit para a interface e Firebase Realtime Database para armazenamento dos dados.

O projeto tem como objetivo facilitar o gerenciamento de produtos, permitindo cadastrar, consultar, editar e excluir registros de forma simples e organizada.

## 🚀 Funcionalidades

- **Cadastro de produtos:** registro de nome, preço de custo, preço de venda, quantidade e categoria.
- **Listagem:** visualização dos produtos cadastrados.
- **Busca:** pesquisa de produtos pelo nome.
- **Filtros:** filtragem de produtos por categoria.
- **Edição:** atualização das informações dos produtos cadastrados.
- **Exclusão:** remoção de produtos com confirmação antes da operação.
- **Banco de dados:** armazenamento das informações no Firebase Realtime Database.

## 🛠️ Tecnologias utilizadas

- Python
- Streamlit
- Firebase Realtime Database
- Firebase Admin SDK
- Git e GitHub

## 📁 Estrutura do projeto

```text
controle-estoque/
│
├── services/
│   ├── __init__.py
│   ├── firebase.py
│   └── produtos.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta do projeto

```bash
cd controle-estoque
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Configure o Firebase

Para executar localmente, disponibilize o arquivo de credenciais da conta de serviço do Firebase com o nome:

```text
firebase-credentials.json
```

O arquivo deve ficar na raiz do projeto.

Configure também o acesso ao Firebase Realtime Database conforme a configuração utilizada em `services/firebase.py`.

**Importante:** nunca compartilhe ou envie suas credenciais do Firebase para o GitHub.

### 7. Execute a aplicação

```bash
streamlit run app.py
```

## 📚 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de praticar e aprofundar conhecimentos em:

- Desenvolvimento de aplicações com Python.
- Manipulação de listas e dicionários.
- Organização de código em módulos e funções.
- Operações CRUD.
- Integração com banco de dados Firebase.
- Desenvolvimento de interfaces com Streamlit.
- Controle de versão com Git e GitHub.

---

Desenvolvido como projeto de estudo e prática em Engenharia de Software.

