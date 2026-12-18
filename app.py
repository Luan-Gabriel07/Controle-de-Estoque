import streamlit as st
from services.produtos import cadastrar_produto, listar_produtos, editar_produtos, buscar_produto, excluir_produto

st.set_page_config(
    page_title="Controle de Estoque",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Controle de Estoque")
st.write("Gerencie seus produtos de forma simples e organizada.")

with st.form("form_cadastro"):
    st.subheader ("Cadastrar Produtos")

    nome = st.text_input("Nome do Produto", key = "nome").strip()

    preco_custo = st.number_input(
        "Valor de Custo", 
        min_value=0.01,
        step=0.01,
        key = "preco_custo")

    preco_venda = st.number_input(
        "Valor de Venda", 
        min_value=0.01,
        step=0.01,
        key = "preco_venda")

    quantidade = st.number_input(
        "Quantidade", 
        min_value=0,
        step=1,
        key = "quantidade")

    opc_categoria = ["Perfume", "Hidratante", "Sabonete", "Desodorante", "Cuidados com o cabelo", "Maquiagem", "Corpo e banho", "Outros"]
    categoria = st.selectbox ("Categoria", opc_categoria, key = "categoria") 

    botao_cadastro = st.form_submit_button ("Cadastrar Produto")

if botao_cadastro == True:
    if not nome:
        st.error("Informe o nome do produto!")
    else:
        cadastrar_produto(nome, preco_custo, preco_venda, quantidade, categoria)
        st.success ("Produto cadastrado com sucesso!")

st.divider()

st.subheader("Produtos Cadastrados")

produtos = listar_produtos()

produtos_filtrados = produtos.copy()

filtro_categoria = st.sidebar.selectbox(
    "Filtrar por Categoria",
    ["Todos", "Perfume", "Hidratante", "Sabonete", "Desodorante", "Cuidados com o cabelo", "Maquiagem", "Corpo e banho", "Outros"]
)

if filtro_categoria != "Todos":
    produtos_filtrados = [
        i for i in produtos_filtrados
        if i["categoria"] == filtro_categoria
    ]

if produtos_filtrados:
    st.dataframe(
        produtos_filtrados,
        column_config={  
            "categoria": "Categoria",
            "id": "ID",
            "nome": "Produto",
            "preco_custo": st.column_config.NumberColumn(
                "Preço de Custo",
                format="R$ %.2f"
            ),
            "preco_venda": st.column_config.NumberColumn(
                "Preço de Venda",
                format="R$ %.2f"
            ),
            "quantidade": "Quantidade"
        },
            use_container_width=True, 
            hide_index=True
    )
else:
    st.info("Nenhum produto encontrado nessa categoria.")


with st.form("form_busca"):
    st.subheader ("Buscar Produtos")

    escolher_produto = st.text_input("Insira o nome do produto")
    botao_escolher = st.form_submit_button ("Buscar produto")

    if botao_escolher:
        produtos_encontrados = []
        
        for i in produtos_filtrados:
            if escolher_produto.strip().lower() in i["nome"].lower():
                produtos_encontrados.append(i)

        if produtos_encontrados:                
            st.dataframe(
                produtos_encontrados,
                use_container_width=True, 
                hide_index=True
            )
        else:
            st.info("Nenhum produto encontrado.")

st.divider()

st.subheader("Editar Produto")

if produtos:
    opc_produtos = { # opc_produtos -> cria um dicionario
        i["nome"] + " - " + i["id"]: i["id"]
        for i in produtos
    }

    produtos_selecionados = st.selectbox(
        "Selecione o produto",
        opc_produtos.keys()
    )

    produto = buscar_produto(opc_produtos[produtos_selecionados])

    with st.form("form_editar"):
        st.subheader("Alterar informações")

        novo_nome = st.text_input(
            "Nome do Produto",
            value=produto["nome"]
        )

        novo_preco_custo = st.number_input(
            "Valor de Custo",
            min_value=0.01,
            step=0.01,
            value=float(produto["preco_custo"])
        )

        novo_preco_venda = st.number_input(
            "Valor de Venda",
            min_value=0.01,
            step=0.01,
            value=float(produto["preco_venda"])
        )

        nova_quantidade = st.number_input(
            "Quantidade",
            min_value=0,
            step=1,
            value=int(produto["quantidade"])
        )   

        opc_categoria = [
            "Perfume", "Hidratante", "Sabonete", "Desodorante",
            "Cuidados com o cabelo", "Maquiagem",
            "Corpo e banho", "Outros"
        ]

        nova_categoria = st.selectbox(
            "Categoria",
            opc_categoria,
            index=opc_categoria.index(produto["categoria"])
        )

        botao_editar = st.form_submit_button("Salvar Alterações")

    if botao_editar:
        if not novo_nome.strip():
            st.error("Informe o nome do produto!")
        else:
            editar_produtos(
                produto["id"],
                novo_nome.strip(),
                novo_preco_custo,
                novo_preco_venda,
                nova_quantidade,
                nova_categoria
            )

            st.success("Produto atualizado com sucesso!")
            st.rerun()

st.divider()

st.subheader("Excluir Produto")

if produtos:
    opc_produtos = {
        i["nome"] + " - " + i["id"]: i["id"]
        for i in produtos
    }

    produto_selecionado = st.selectbox(
        "Selecione o produto que deseja excluir",
        opc_produtos.keys(),
        key="produto_excluir"
    )

    @st.dialog("Confirmar exclusão")
    def confirmar_exclusao():
        st.write("Tem certeza de que deseja excluir este produto?")

        if st.button("Sim, excluir"):
            excluir_produto(opc_produtos[produto_selecionado])
            st.success("Produto excluído com sucesso!")
            st.rerun()

        if st.button("Cancelar"):
            st.rerun()

    if st.button("Excluir Produto"):
        confirmar_exclusao()

else:
    st.info("Não existem produtos cadastrados para excluir.")