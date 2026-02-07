from wtforms.validators import email
from flask import Flask, render_template, request
import math
import forms
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)
app.secret_key = 'clave_secreta'
csrf = CSRFProtect(app)
# Decorador o ruta
@app.route("/")
def index():
    title = "IDGS804 - INTRO FLASK"
    listado = ['Axel', 'Kevin', "Pedro", "Luisa"]
    return render_template("index.html")# title=title, listado=listado)


@app.route('/saludo1')
def saludo1():
    return render_template("saludo1.html")

@app.route('/saludo2')
def saludo2():
    return render_template("saludo2.html")

@app.route('/operaciones')
def operasBas():
    return render_template("operaBas.html")

@app.route("/cinepolis", methods=['GET','POST'])
def cinepolis():
    precio = 12.0
    compramax = 7
    mas5 = 0.15
    entre3a5 = 0.10
    cinemaco = 0.10
    
    form = forms.useFormCinepolis(request.form)
    submitted = None
    error = None
    
    if request.method == 'POST':
        if form.validate():
            nombre = form.nombre.data
            compradores = form.cantidadCompradores.data
            tarjetaCinemaco_value = request.form.get('tarjetaCinemaco', 'n')
            tarjetaCinemaco = tarjetaCinemaco_value == 'y'
            boletos = form.cantidadBoletos.data
            
            if compradores < 1:
                compradores = 1
            
            max_total = compradores * compramax
            if boletos > max_total:
                error = f"Cada persona puede comprar máximo {compramax} boletos. Máximo permitido para {compradores} comprador(es): {max_total}."
                submitted = {
                    'nombre': nombre,
                    'cantidadCompradores': compradores,
                    'tarjetaCinemaco': 'Si' if tarjetaCinemaco else 'No',
                    'cantidadBoletos': boletos,
                    'valor': ''
                }
            else:
                total = boletos * precio
                if tarjetaCinemaco:
                    total = total * (1 - cinemaco)
                if boletos > 5:
                    total = total * (1 - mas5)
                elif boletos >= 3:
                    total = total * (1 - entre3a5)
                submitted = {
                    'nombre': nombre,
                    'cantidadCompradores': compradores,
                    'tarjetaCinemaco': 'Si' if tarjetaCinemaco else 'No',
                    'cantidadBoletos': boletos,
                    'valor': f"{total:.2f}"
                }
    
    return render_template("cinepolis.html", form=form, submitted=submitted, error=error)

@app.route("/hola")
def func():
    return 'Hola Mundo!'

@app.route("/user/<string:user>")
def user(user):
    return f'Hola {user}!'

@app.route("/numero/<int:n>")
def numero(n):
    return f'<h1> Número: {n} </h1>'

@app.route("/user/<int:id>/<string:username>")
def username(id,username):
    return f'<h1> Hola, {username}! Tu ID es: {id}!</h1>'

@app.route("/suma/<float:n1>/<float:n2>")
def suma(n1,n2):
    return f'<h1> la suma es: {n1+n2} </h1>'

@app.route("/default/")
@app.route("/default/<string:param>")
def func2(param="juan"):
    return f'<h1> Hola, {param}! </h1>'

@app.route("/OperasBas",methods=['GET','POST'])
def operasbas():
    result = None
    if request.method == 'POST':
        n1 = float(request.form.get('num1'))
        n2 = float(request.form.get('num2'))
        if 'suma' in request.form.get('operacion'):
            result = n1 + n2
        elif 'resta' in request.form.get('operacion'):
            result = n1 - n2
        elif 'multiplicacion' in request.form.get('operacion'):
            result = n1 * n2
        elif 'division' in request.form.get('operacion'):
            if n2 != 0:
                result = n1 / n2
            else:
                result = 'Error: División por cero'  
        else:
            result = 'Operación no válida'                    
    return render_template("operaBas.html", result=result)

# Methods GET y POST me 
@app.route("/operas",methods=['GET','POST'])
def operas():
    return '''
        <form action="/resultado" method="post"> <label>Número 1:</label>
            <input type="text" name="num1" required> <br>
            <label>Número 2:</label>
            <input type="text" name="num2" required> <br>
            <input type="submit" value="Sumar">
        </form>
    '''

@app.route('/resultado',methods=['GET','POST'])
def result1():
    n1= request.form.get('num1')
    n2= request.form.get('num2')
    return f"<h1>lA SUMA ES:{float(n1)+float(n2)}</h1>"

# calcular la distancia entre dos puntos
@app.route('/distancia', methods=['GET', 'POST'])
def distancia():
    result = None
    if request.method == 'POST':
        x1 = float(request.form.get('x1'))
        y1 = float(request.form.get('y1'))
        x2 = float(request.form.get('x2'))
        y2 = float(request.form.get('y2'))
        result = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return render_template("distancia.html", result=result)


#formuario de alumnos
@app.route('/alumnos', methods=['GET', 'POST'])
def alumnos():
    mat = 0
    nom = ''
    ape = ''
    email = ''
    alumno_class= forms.UserForm(request.form)
    if request.method == 'POST' and alumno_class.validate():
        mat = alumno_class.matricula.data
        nom = alumno_class.nombre.data
        ape = alumno_class.apellido.data
        email = alumno_class.correo.data
    return render_template("alumnos.html",form=alumno_class, mat=mat, nom=nom, ape=ape, email=email)


if __name__ == "__main__":
    csrf.init_app(app)
    app.run(host="127.0.0.1", port=5051, debug=True)