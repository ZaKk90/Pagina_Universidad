from flask import Flask, render_template, abort

app = Flask(__name__)

# Diccionario de programas profesionales
programas_data = {
    "sistemas": {
        "titulo": "Ingeniería de Sistemas",
        "descripcion": "Forma profesionales capaces de diseñar, desarrollar y mantener sistemas de información y software.",
        "duracion": "5 años",
        "titulo_otorgado": "Ingeniero/a de Sistemas"
    },
    "medicina": {
        "titulo": "Medicina",
        "descripcion": "Prepara médicos con formación científica, ética y humanística para atender la salud de la población.",
        "duracion": "6 años",
        "titulo_otorgado": "Médico Cirujano"
    },
    "psicologia": {
        "titulo": "Psicología",
        "descripcion": "Estudia el comportamiento humano para promover la salud mental y el bienestar.",
        "duracion": "5 años",
        "titulo_otorgado": "Psicólogo/a"
    },
    "derecho": {
        "titulo": "Derecho",
        "descripcion": "Forma profesionales del derecho con sólidos conocimientos jurídicos y sentido ético.",
        "duracion": "5 años",
        "titulo_otorgado": "Abogado/a"
    }
    # Puedes seguir agregando más programas aquí...
}

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/mision')
def mision():
    return render_template('mision.html')

@app.route('/vision')
def vision():
    return render_template('vision.html')

@app.route('/programas')
def programas():
    return render_template('programas.html', programas=programas_data)

@app.route('/programas/<nombre_programa>')
def programa_detalle(nombre_programa):
    programa = programas_data.get(nombre_programa)
    if not programa:
        abort(404)
    return render_template('programa_detalle.html', **programa)

if __name__ == '__main__':
    app.run(debug=True)
