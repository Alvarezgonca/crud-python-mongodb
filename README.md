# CRUD Python + MongoDB (Minecraft)

Exemplo simples de CRUD usando Python e MongoDB (via Docker) para jogadores de Minecraft.

## Como rodar


1. Suba o MongoDB com Docker:
	```bash
	docker compose up -d
	```

2. Instale as dependências (se ainda não fez):
	```bash
	python3 -m venv venv
	source venv/bin/activate
	pip install -r requirements.txt
	```

3. Rode o script Python manualmente:
	```bash
	python main.py
	```

O script executa as operações de criar, ler, atualizar e deletar um jogador de Minecraft no banco de dados.

## O que o código faz
- Conecta ao MongoDB local usando pymongo.
- Cria um jogador de Minecraft (nickname, nível, diamantes).
- Lista todos os jogadores cadastrados.
- Atualiza o nível e diamantes do jogador.
- Remove o jogador do banco.
- Mostra o resultado de cada operação no terminal.


## Observações
- O banco de dados e a coleção são criados automaticamente na primeira execução.
