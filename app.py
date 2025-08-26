from flask import Flask, render_template, request
import re
from validate_docbr import CPF, CNPJ

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None

    if request.method == 'POST':
        documento = request.form['documento']
        documento = re.sub(r'[^0-9]', '', documento)  # Remove tudo que não for número

        if len(documento) == 11:
            validador = CPF()
            if validador.validate(documento):
                resultado = "CPF válido ✅"
            else:
                resultado = "CPF inválido ❌"

        elif len(documento) == 14:
            validador = CNPJ()
            if validador.validate(documento):
                resultado = "CNPJ válido ✅"
            else:
                resultado = "CNPJ inválido ❌"
        else:
            resultado = "Número inválido. Digite um CPF (11 dígitos) ou CNPJ (14 dígitos)."

    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
