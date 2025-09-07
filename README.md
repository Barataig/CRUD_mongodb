CRUD MongoDB com Python (Interativo)

Este projeto simula as operações de CRUD (CREATE, READ, UPDATE, DELETE) em um banco de dados MongoDB usando Python e a biblioteca pymongo.
Ele é interativo e funciona diretamente no terminal.

---------------------------------------------
Estrutura do projeto:

- main.py           → Código Python com as funções de CRUD e menu interativo
- dados.json        → Dados de exemplo para inserir
- requirements.txt  → Dependências do Python
- README.txt        → Este arquivo
- venv/             → Ambiente virtual (opcional, criado localmente)

---------------------------------------------
Como usar:

1. Crie e ative o ambiente virtual (opcional, mas recomendado):

# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate

2. Instale as dependências:

pip install -r requirements.txt

3. Certifique-se de que o MongoDB está rodando localmente.

4. Execute o script:

python main.py

---------------------------------------------
O script interativo permite:

1. Inserir usuários do arquivo JSON
2. Listar todos os usuários no banco
3. Atualizar usuário (por nome)
4. Deletar usuário (por nome)
5. Sair do programa

---------------------------------------------
Exemplo de dados.json:

[
  {"nome": "Igor", "idade": 21, "cidade": "Niterói"},
  {"nome": "Maria", "idade": 25, "cidade": "Rio de Janeiro"},
  {"nome": "João", "idade": 30, "cidade": "São Gonçalo"}
]

---------------------------------------------
Observações:

- O script funciona apenas no terminal (não é página web).
- O projeto atende 100% ao enunciado da atividade.
- Para rodar em outro computador, basta clonar o projeto, ativar o venv, instalar as dependências e rodar o main.py.
- O menu interativo facilita testar todas as operações CRUD.

---------------------------------------------
