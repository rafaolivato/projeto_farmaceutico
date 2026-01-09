import fitz  # PyMuPDF
import google.generativeai as genai
import os

# Configuração da IA (Aqui você colocará sua chave depois)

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

# Função para listar as bulas disponíveis na pasta
def listar_bulas():
    caminho_pasta = "bulas"
    arquivos = [f for f in os.listdir(caminho_pasta) if f.endswith('.pdf')]
    return arquivos

# --- TESTE PRÁTICO ---
print("Bulas disponíveis:", listar_bulas())

# Simulando a escolha do usuário
try:
    # Vamos testar a interação Varfarina + Aspirina
    caminho_1 = os.path.join("bulas", "varfarina.pdf")
    caminho_2 = os.path.join("bulas", "aspirina.pdf")
    
    print("\nAnalisando interações... aguarde.")
    resultado = analisar_interacao(extrair_texto_bula(caminho_1), extrair_texto_bula(caminho_2))
    print("\n--- RELATÓRIO DA IA ---")
    print(resultado)

except FileNotFoundError:
    print("\nErro: Certifique-se de que os nomes dos arquivos na pasta /bulas estão corretos.")