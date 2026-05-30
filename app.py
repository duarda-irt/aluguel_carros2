import streamlit as st
import pandas as pd

df = pd.read_csv("estoque.csv")


st.title("RT motors  - aluguel de carros")
st.sidebar.title("Escolha seu modelo: ")
st.sidebar.image("logo.png")

carros = ["Toro", "Onix", "HB20", "Creta"]
carros = df["carro"].to_list()

opcao = st.sidebar.selectbox("Selecione o carro que deseja alugar:", carros)

st.image(f"{opcao}.png")
st.markdown(f"## O modelo alugado foi: {opcao}")
st.markdown("---")

valor_dias = st.text_input(f"por quantos dias o {opcao} foi alugado?")
valor_km = st.text_input(f"quantos km voce rodou com o {opcao}?")

dados_opcao = df[  df["carro"] == opcao].iloc[0]
dia_opcao = dados_opcao["valor_dia"]
km_opcao = dados_opcao["valor_km"]



if opcao == "Toro" :
    diaria = 1500

elif opcao == "Onix" :
    diaria = 1200

elif opcao == "HB20":
    diaria= 1150

elif opcao == "Creta":
    diaria= 1120

if st.button("calcular"):
    dias = int(valor_dias)
    km = float(valor_km)
    
    total_dias = dias * diaria 
    total_km = km * 0.15
    aluguel_total = total_dias + total_km
    st.warning(f'voce alugou o {opcao} por {dias} dias e rodou {km} km. O valor total a pagar é R${aluguel_total:.2f}')

st.title("Veja nosso estoque completo")

st.dataframe(df[[ "carro", "valor_dia", "valor_km"]])