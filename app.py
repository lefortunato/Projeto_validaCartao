from flask import Flask, render_template, request
from validator import identificar_bandeira

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    bandeira = None
    numero_digitado = ""
    
    if request.method == 'POST':
        numero_digitado = request.form.get('numero_cartao', '')
        bandeira = identificar_bandeira(numero_digitado)
        
    return render_template('index.html', bandeira=bandeira, numero=numero_digitado)

if __name__ == '__main__':
    app.run(debug=True)