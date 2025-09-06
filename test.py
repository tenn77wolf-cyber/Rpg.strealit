import streamlit as st
import random

st.title("Gerador de nomes aleatórios para RPG")

st.write("Clique no botão abaixo para gerar um nome aleatório para seu personagem de RPG.")


nomes = [
    "Radagon, o Conquistador",
    "Ellipssisa, a Sábia",
    "Thalor, o Guerreiro",
    "Morgath, o Sombrio",
    "Elowen, a Guardiã da Floresta",
    "Kael, o Andarilho das Chamas",
    "Sylvara, a Arqueira das Sombras",
    "Drogath, o Senhor das Batalhas"
]

if st.button("Gerar nome"):
    nome = random.choice(nomes)  
    st.success(f"O nome gerado é: {nome}")
