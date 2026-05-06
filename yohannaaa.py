import streamlit as st 
st.title('Calculadora de Combustivel ')
st.subheader('Gasolina x Etanol ')

gasolina = st.number_input('Digite o valor da gasolina',min_value= 0.0)
etanol = st.number_input('Digite o valor do metanol',min_value= 0.0)
if gasolina >0: 
    resultado = etanol/gasolina
    if resultado <0.70:
        msg = 'Abasteça com etanol'
    else:
        msg = 'Abasteça com gasolina'
else:
    st.warning("Digite um valor acima de zero")
if st.button('Calcular'):
    st.info(msg)