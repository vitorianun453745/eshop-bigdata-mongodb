import streamlit as st
from pymongo import MongoClient
import pandas as pd

# CONEXÃO COM MONGODB
client = MongoClient("mongodb://localhost:27017/")

db = client["eshop_brasil"]
colecao = db["produtos"]

st.set_page_config(page_title="E-Shop Brasil", layout="wide")

st.title("🛒 Sistema E-Shop Brasil")
st.subheader("Gerenciamento de Produtos com MongoDB + Streamlit")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Inserir Produto",
        "Visualizar Produtos",
        "Editar Produto",
        "Excluir Produto"
    ]
)

# INSERIR PRODUTO
if menu == "Inserir Produto":

    st.header("Inserir Produto")

    nome = st.text_input("Nome do Produto")
    categoria = st.text_input("Categoria")
    preco = st.number_input("Preço", min_value=0.0, format="%.2f")
    estoque = st.number_input("Estoque", min_value=0)

    if st.button("Salvar Produto"):

        produto_completo = nome + " - " + categoria

        dados = {
            "nome": nome,
            "categoria": categoria,
            "preco": preco,
            "estoque": estoque,
            "produto_completo": produto_completo
        }

        colecao.insert_one(dados)

        st.success("Produto inserido com sucesso!")

# VISUALIZAR
elif menu == "Visualizar Produtos":

    st.header("Produtos Cadastrados")

    dados = list(colecao.find())

    if dados:

        for item in dados:
            item["_id"] = str(item["_id"])

        df = pd.DataFrame(dados)

        st.dataframe(df)

    else:
        st.warning("Nenhum produto cadastrado.")

# EDITAR
elif menu == "Editar Produto":

    st.header("Editar Produto")

    dados = list(colecao.find())

    nomes = [item["nome"] for item in dados]

    if nomes:

        produto_selecionado = st.selectbox(
            "Selecione o produto",
            nomes
        )

        produto = colecao.find_one({"nome": produto_selecionado})

        novo_nome = st.text_input(
            "Novo Nome",
            produto["nome"]
        )

        nova_categoria = st.text_input(
            "Nova Categoria",
            produto["categoria"]
        )

        novo_preco = st.number_input(
            "Novo Preço",
            value=float(produto["preco"])
        )

        novo_estoque = st.number_input(
            "Novo Estoque",
            value=int(produto["estoque"])
        )

        if st.button("Atualizar Produto"):

            produto_completo = novo_nome + " - " + nova_categoria

            colecao.update_one(
                {"nome": produto_selecionado},
                {
                    "$set": {
                        "nome": novo_nome,
                        "categoria": nova_categoria,
                        "preco": novo_preco,
                        "estoque": novo_estoque,
                        "produto_completo": produto_completo
                    }
                }
            )

            st.success("Produto atualizado com sucesso!")

    else:
        st.warning("Nenhum produto encontrado.")

# EXCLUIR
elif menu == "Excluir Produto":

    st.header("Excluir Produto")

    dados = list(colecao.find())

    nomes = [item["nome"] for item in dados]

    if nomes:

        produto_selecionado = st.selectbox(
            "Selecione o produto para excluir",
            nomes
        )

        if st.button("Excluir Produto"):

            colecao.delete_one(
                {"nome": produto_selecionado}
            )

            st.success("Produto excluído com sucesso!")

    else:
        st.warning("Nenhum produto encontrado.")