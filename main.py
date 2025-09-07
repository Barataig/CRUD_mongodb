import json
from pymongo import MongoClient

# Conexão com MongoDB local
client = MongoClient("mongodb://localhost:27017/")
db = client["meu_banco"]
colecao = db["usuarios"]

# --- Funções CRUD ---

def criar_usuarios_do_json(arquivo_json):
    """Insere usuários do JSON apenas se não existirem no banco"""
    try:
        with open(arquivo_json, "r", encoding="utf-8") as f:
            dados = json.load(f)
        count = 0
        for usuario in dados:
            # Verifica se já existe (case-insensitive)
            if not colecao.find_one({"nome": {"$regex": f"^{usuario['nome']}$", "$options": "i"}}):
                colecao.insert_one(usuario)
                count += 1
        print(f"{count} novos documentos inseridos com sucesso!")
    except Exception as e:
        print("Erro ao inserir dados:", e)

def ler_todos_usuarios():
    """Exibe todos os usuários cadastrados"""
    usuarios = list(colecao.find())
    if usuarios:
        print("\nUsuários no banco:")
        for usuario in usuarios:
            print(usuario)
    else:
        print("Nenhum usuário encontrado.")

def atualizar_usuario(nome, novo_valor):
    """Atualiza um usuário pelo nome (case-insensitive)"""
    resultado = colecao.update_one(
        {"nome": {"$regex": f"^{nome}$", "$options": "i"}},  # case-insensitive
        {"$set": novo_valor}
    )
    if resultado.modified_count:
        print("Usuário atualizado com sucesso!")
    else:
        print("Nenhum usuário encontrado ou nada foi alterado.")

def deletar_usuario(nome):
    """Deleta um usuário pelo nome (case-insensitive)"""
    resultado = colecao.delete_one(
        {"nome": {"$regex": f"^{nome}$", "$options": "i"}}
    )
    if resultado.deleted_count:
        print("Usuário deletado com sucesso!")
    else:
        print("Nenhum usuário encontrado com esse nome.")

# --- Menu ---
def menu():
    while True:
        print("\n=== CRUD MongoDB Interativo ===")
        print("1. Inserir usuários do JSON")
        print("2. Listar todos os usuários")
        print("3. Atualizar usuário")
        print("4. Deletar usuário")
        print("5. Sair")
        escolha = input("Escolha uma opção (1-5): ").strip()

        if escolha == "1":
            arquivo = input("Digite o nome do arquivo JSON (ex: dados.json): ").strip()
            criar_usuarios_do_json(arquivo)
        elif escolha == "2":
            ler_todos_usuarios()
        elif escolha == "3":
            nome = input("Digite o nome do usuário que deseja atualizar: ").strip()
            campo = input("Digite o campo que deseja atualizar (ex: idade, cidade, email): ").strip()
            valor = input(f"Digite o novo valor para {campo}: ").strip()
            if valor.isdigit():
                valor = int(valor)
            atualizar_usuario(nome, {campo: valor})
        elif escolha == "4":
            nome = input("Digite o nome do usuário que deseja deletar: ").strip()
            deletar_usuario(nome)
        elif escolha == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

# --- Execução principal ---
if __name__ == "__main__":
    menu()
