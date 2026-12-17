import streamlit as st
from services.produtos import cadastrar_produto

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