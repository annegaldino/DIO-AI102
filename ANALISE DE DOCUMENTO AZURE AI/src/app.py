import streamlit as st
from utils.Config import Config
from services.blob_service import upload_blob
from services.credit_card_service import analize_credit_card

def configure_interface():
    ##st.set_page_config(page_title="Azure AI Document Analysis", layout="wide")
    st.title("Upload desafio Azure AI Document Analysis")
    uploaded_file = st.file_uploader("Escolha um arquivo para análise", type=["jpg","png","jpeg"])
    if uploaded_file is not None:
        fileName = uploaded_file.name
        blob_url = upload_blob(uploaded_file, fileName)
        if blob_url:
            st.success(f"Arquivo '{fileName}' carregado com sucesso!")
            st.write(f"URL do arquivo: {blob_url}")
            credit_card_info = analize_credit_card(blob_url)
            st.write(credit_card_info)
            show_image(blob_url, credit_card_info)
        else:
            st.error("Erro ao carregar o arquivo. Tente novamente.")    
def show_image(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem carregada", use_column_width=True)
    st.write("Resultado da Validação do Cartão de Crédito")
    st.subheader("Informações do cartão de crédito:")
    if credit_card_info and credit_card_info["card_name"]:
        st.markdown("<h1 style='color: green;'>Cartão de Crédito Válido</h1>", unsafe_allow_html=True)
        st.write(f"**Nome do Titular:** {credit_card_info['card_name']}")
    else:
        st.markdown("<h1 style='color: red;'>Cartão de Crédito Inválido</h1>", unsafe_allow_html=True)

if __name__ == "__main__":
    configure_interface()