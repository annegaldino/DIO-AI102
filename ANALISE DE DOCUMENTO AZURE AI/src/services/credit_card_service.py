from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from utils.Config import Config

def analize_credit_card(blob_url):
    try:
        credential = AzureKeyCredential(Config.KEY)
        document_Client = DocumentIntelligenceClient(Config.ENDPOINT, credential)
        card_info = document_Client.begin_analyze_document("prebuilt-creditCard", 
                                                           AnalyzeDocumentRequest(url_source=blob_url))
        result = card_info.result()
        
        for document in result.documents:
            fields = document.get("fields", {})
            return {
                "card_name": fields.get("CardHolderName", {}).get("content") ,
                "card_number": fields.get("CardNumber", {}).get("content"),
                "expiration_date": fields.get("ExpirationDate", {}).get("content"),
                "bank_name": fields.get("PaymentNetwork", {}).get("content"),
            }

    except Exception as e:
        print(f"Erro ao analisar o cartão de crédito: {e}")
        return None
    