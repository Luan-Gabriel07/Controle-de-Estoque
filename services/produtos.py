from services.firebase import db

def cadastrar_produto(nome, preco_custo, preco_venda, quantidade, categoria):
    
    referencia = db.reference("produtos") # acessa o caminho que vamos utilizar

    novo_produto = referencia.push() # .push() cria um novo registro dentro de produtos
    identificador = novo_produto.key
    
    produto = {
        "id": identificador,
        "nome": nome,
        "preco_custo": preco_custo,
        "preco_venda": preco_venda,
        "quantidade": quantidade,
        "categoria": categoria
    }
    novo_produto.set(produto) # .set() salvar os dados

def listar_produtos():
    referencia = db.reference("produtos")

    produtos = referencia.get() # .get() recupera os dados armazenados em uma referencia
    
    if produtos:
        return list(produtos.values()) # list -> trasnforma os valores em lista
                                       # .values() -> retorna os valores do dicionario
    else:
        return []

def editar_produtos(identificador, nome, preco_custo, preco_venda, quantidade, categoria):
    referencia = db.reference(f"produtos/{identificador}")
    produto = {
            "id": identificador,
            "nome": nome,
            "preco_custo": preco_custo,
            "preco_venda": preco_venda,
            "quantidade": quantidade,
            "categoria": categoria
        }

    referencia.set(produto)

def buscar_produto(identificador):
    produtos = listar_produtos()

    for produto in produtos:
        if identificador == produto["id"]:
            return produto

    return None

def excluir_produto(identificador):
    referencia = db.reference(f"produtos/{identificador}")
    referencia.delete()