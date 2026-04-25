from flask import Flask, request, redirect, render_template, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///meubanco.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Clientes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    senha = db.Column(db.String(80), nullable=False)


@app.route('/')
def inicio():
    return render_template('1 pagina inicial.html')


@app.route('/1 pagina inicial')
def pagina1():
    return render_template('1 pagina inicial.html')


@app.route('/pagina de mentoria')
def mentoria():
    return render_template('pagina de mentoria.html')


@app.route('/2 pagina de cadastro', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']

        cliente = Clientes(nome=nome, email=email, senha=senha)
        db.session.add(cliente)
        db.session.commit()

        return redirect('/pagina de vagas')

    return render_template('2 pagina de cadastro.html')


@app.route('/pagina_login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        cliente = Clientes.query.filter_by(email=email, senha=senha).first()

        if cliente:
            return redirect('/pagina de vagas')
        else:
            return redirect('/pagina_login')

    return render_template('pagina_login.html')


@app.route('/pagina de vagas')
def vagas():
    return render_template('pagina de vagas.html')


@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cliente = Clientes.query.get_or_404(id)

    if request.method == 'POST':
        cliente.nome = request.form['nome']
        cliente.email = request.form['email']
        cliente.senha = request.form['senha']

        db.session.commit()
        return redirect('/Lista_de_clientes')

    return render_template('editar.html', clientes=cliente)


@app.route('/deletar/<int:id>')
def deletar(id):
    cliente = Clientes.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()

    return redirect('/Lista_de_clientes')


@app.route('/Lista_de_clientes')
def lista():
    clientes = Clientes.query.all()
    return render_template('Lista_de_clientes.html', clientes=clientes)


with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(debug=True)