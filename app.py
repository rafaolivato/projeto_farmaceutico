import fitz  # PyMuPDF
import google.generativeai as genai

# Configuração da IA (Aqui você colocará sua chave depois)
genai.configure(api_key="AIzaSyDWsKc7tPmd80Y5FGrEV9b7um5MpLL8poI")
model = genai.GenerativeModel('gemini-1.5-flash')

def extrair_texto_bula(caminho_pdf):
    doc = fitz.open(caminho_pdf)
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    return texto

def analisar_interacao(texto_bula_a, texto_bula_b):
    prompt = f"""
    Você é um Farmacêutico Clínico. Analise os textos das duas bulas abaixo.
    Identifique se há interação medicamentosa entre elas.
    
    Responda no seguinte formato:
    RISCO: [Grave, Moderado, Baixo ou Sem Interação]
    RESUMO: [Explicação rápida]
    CONDUTA: [O que o paciente deve fazer]
    
    TEXTO BULA A: {texto_bula_a[:5000]} 
    TEXTO BULA B: {texto_bula_b[:5000]}
    """
    # Usamos [:5000] para não enviar um texto longo demais na fase de teste
    response = model.generate_content(prompt)
    return response.text

# --- TESTE DO PROGRAMA ---
# caminho_1 = "bula_aspirina.pdf"
# caminho_2 = "bula_varfarina.pdf"
# print(analisar_interacao(extrair_texto_bula(caminho_1), extrair_texto_bula(caminho_2)))