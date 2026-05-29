from flask import Flask, render_template, request, redirect, url_for
from database import executar_query

app = Flask (__name__)

@app.route('/')
def index():
    sql = "SELECT * FROM INVENTARIO ORDER BY ID ASC"
    itens = executar_query(sql, fetch=True)
    return render_template('index.html', inventario=itens or [])

@app.route('/adicionar', methods=['POST'])
def adicionar():
    nome = request.form['nome']
    preco = request.form['preco']
    quantidade = request.form['quantidade']

    sql = "INSERT INTO INVENTARIO (NOME, PRECO, QUANTIDADE) VALUES (%s,%s,%s)"

    executar_query(sql, (nome,float(preco),int(quantidade)))
    return redirect(url_for('index'))

@app.route('/excluir/<int:id_produto>')
def excluir(id_produto):
    sql = "DELETE FROM INVENTRAIO WHERE ID = %s"

    executar_query(sql, (id_produto))

@app.route('/alterar_qtd/<int:id_produto>')
def alterar(id_produto, incremento):
    sql = "UPDATE INVENTARIO SET QUANTIDADE = GREATEST(0, quantidade + %s) WHERE id = %s"
    executar_query(sql, (incremento, id_produto))


if __name__ == '__main__':
    app.run(debug=True, port=8000)