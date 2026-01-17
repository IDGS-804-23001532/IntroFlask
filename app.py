from flask import Flask, render_template, request

app = Flask(__name__)

# Decorador o ruta
@app.route("/")
def index():
    title = "IDGS804 - INTRO FLASK"
    listado = ['Axel', 'Kevin', "Pedro", "Luisa"]
    return render_template('index.html', title=title, listado=listado)

@app.route('/saludo1')
def saludo1():
    return render_template("saludo1.html")

@app.route('/saludo2')
def saludo2():
    return render_template("saludo2.html")

@app.route('/operaciones')
def operasBas():
    return render_template("operacionesBas.html")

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
@app.route("/default/<string:parm>")
def func2(param="juan"):
    return f'<h1> Hola, {param}! </h1>'

@app.route("/operas")
def operas():
    return '''
        <form>
            <label for="name">Name:</label>
            <input type="text" id="name" name="name" required>
            </br>
            <label for="name">apaterno:</label>
            <input type="text" id="name" name="name" required>
            </br>
            <input type="submit" value="Submit">
        </form>
    '''
@app.route('/resultado',methods=['GET','POST'])
def result1():
    n1= request.form.get('num1')
    n2= request.form.get('num2')
    return f"<h1>lA SUMA ES:{float(n1)+float(n2)}</h1>"


if __name__ == "__main__":
    app.run(debug=True)