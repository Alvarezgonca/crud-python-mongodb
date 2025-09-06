
from pymongo import MongoClient

# Configurações de conexão fixas para uso local com MongoDB em Docker
MONGO_HOST = 'localhost'
MONGO_PORT = 27017
MONGO_USER = 'root'
MONGO_PASS = 'root'


# Conexão com autenticação
client = MongoClient(f'mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}/')
db = client['minecraft_db']
colecao = db['jogadores_minecraft']


def criar():
    jogador = {
        "nickname": "SteveBr",
        "nivel": 5,
        "diamantes": 12
    }
    resultado = colecao.insert_one(jogador)
    print(f"Jogador criado com id: {resultado.inserted_id}")

def ler():
    print("Jogadores cadastrados:")
    for doc in colecao.find():
        print(f"Nickname: {doc.get('nickname')}, Nível: {doc.get('nivel')}, Diamantes: {doc.get('diamantes')}")

def atualizar():
    resultado = colecao.update_one(
        {"nickname": "SteveBr"},
        {"$set": {"nivel": 6, "diamantes": 20}}
    )
    print(f"Jogadores atualizados: {resultado.modified_count}")

def deletar():
    resultado = colecao.delete_one({"nickname": "SteveBr"})
    print(f"Jogadores removidos: {resultado.deleted_count}")

if __name__ == "__main__":
    print("--- CREATE ---")
    criar()
    print("--- READ ---")
    ler()
    print("--- UPDATE ---")
    atualizar()
    print("--- READ ---")
    ler()
    print("--- DELETE ---")
    deletar()
    print("--- READ ---")
    ler()
