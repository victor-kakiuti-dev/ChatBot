from flask import Flask, render_template, request
import joblib
import re
import unicodedata

try:
    model = joblib.load("model2.pkl")
except Exception as e:
    print(f"Erro ao carregar o modelo: {e}")

app = Flask(__name__)

def preprocessar_texto(texto):
    # Converte para minúsculas
    texto = texto.lower()
    # Remove acentos
    texto = unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('utf-8')
    # Remove pontuações
    texto = re.sub(r'[^\w\s]', '', texto)
    return texto

@app.route('/', methods=['GET', 'POST'])
def home():
    response = ''
    if request.method == 'POST':
        mensagem = request.form['mensagem']
        mensagem = preprocessar_texto(mensagem)
        response = model.predict([mensagem])
    return render_template('index.html', response=response)

if __name__ == '__main__':
    app.run(debug=True) 