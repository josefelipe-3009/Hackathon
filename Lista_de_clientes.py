from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///meubanco.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Clientes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    senha = db.Column(db.String(8), nullable=False)




@app.route('/')
def listar_clientes():
    termo_busca = request.args.get('busca')
    if termo_busca:
        clientes = Clientes.query.filter(Clientes.nome.ilike(f'%{termo_busca}%')).all()
    else:
        clientes = Clientes.query.all()
    return render_template('Lista_de_clientes.html', clientes=clientes)

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    clientes = Clientes.query.get_or_404(id)
    if request.method == 'POST':
        clientes.nome = request.form['nome']
        clientes.email = request.form['email']
        clientes.senha = request.form['senha']
        db.session.commit()
        return redirect('/Lista_de_clientes')
    return render_template('editar.html', clientes=clientes)
@app.route('/deletar/<int:id>')
def deletar_cliente(id):
    cliente = Clientes.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    return redirect(url_for('listar_clientes'))


__name__ =='__main__'
app.run(debug=True)
