# 1 - Importar
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# "Banco de Dados" - Simples Lista (Persistênte)
lista_tarefas = [
    "Aprender HTML",
    "Lutar MMA",
    "Fazer o Almoço",
    "Finalizar o curso"
]

# Rotas - senai.com/aluno
# Rota padrão do site
# GET - Listar, POST - Cadastrar


@app.route("/", methods=['GET', 'POST'])
def index():  # Index poderia ser: home
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']

        # Adiciono a nova tarefa na lista
        lista_tarefas.append(nova_tarefa)

        # redireciono para o index (recarregar a página)
        return redirect(url_for('index'))

    return render_template("index.html", tarefas=lista_tarefas)


# Executando o servidor
if __name__ == '__main__':
    app.run(debug=True)
