
# 🧩 Projeto Flask – Lista de Tarefas  

<<img width="1279" height="593" alt="Captura de tela Valendo web pyhon" src="https://github.com/user-attachments/assets/3022c956-7a35-44bd-9d54-4224af70bc28" />
 />


## 🎯 Objetivo  
Este projeto foi desenvolvido durante a **última aula do curso de Programação em Python no SENAI São Caetano do Sul**.  
O objetivo foi criar uma aplicação web simples utilizando **Flask**, aplicando na prática os conceitos de **CRUD** (*Create, Read, Update e Delete*).  

A aplicação tem como propósito demonstrar de forma prática:
- Leitura e exibição de dados (Read);
- Criação de novas tarefas (Create);
- Exclusão de itens (Delete);
- Preparação para futuras implementações de edição (Update).  

---

```
```
## 🧱 Estrutura do Projeto  

```

api_tarefas/
│
├── app.py                 # Arquivo principal com as rotas Flask
└── templates/
└── index.html         # Página visual com HTML e CSS integrados

````

---

## 🛠️ Tecnologias Utilizadas  

- **Python 3.12+**  
- **Flask** (micro framework para aplicações web)  
- **HTML5 / CSS3**  
- **Jinja2** (template engine do Flask)  

---

## 🚀 Como Executar o Projeto  

1. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
````

2. Instale o Flask:

   ```bash
   pip install flask
   ```
3. Execute o servidor:

   ```bash
   python app.py
   ```
4. Abra o navegador e acesse:

   ```
   http://127.0.0.1:5000/
   ```

---

## 💻 Código Atual

```python
# 1 - Importar
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# "Banco de Dados" - Lista simples (persistente durante a execução)
lista_tarefas = [
    "Aprender HTML",
    "Lutar MMA",
    "Fazer o Almoço",
    "Finalizar o curso"
]

# Rota principal
@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']
        lista_tarefas.append(nova_tarefa)
        return redirect(url_for('index'))
    return render_template("index.html", tarefas=lista_tarefas)

# Executando o servidor
if __name__ == '__main__':
    app.run(debug=True)
```

---

## 🧩 Estrutura HTML (`templates/index.html`)

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lista de Tarefas</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background-color: #f0f2f5;
            color: #333;
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
        }
        .container {
            width: 100%;
            max-width: 600px;
            background-color: #ffffff;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
            padding: 24px;
        }
        h1, h2 {
            color: #1c1e21;
            border-bottom: 2px solid #f0f2f5;
            padding-bottom: 10px;
        }
        form {
            display: flex;
            margin-bottom: 20px;
            align-items: center;
        }
        input[type="text"] {
            flex-grow: 1;
            border: 2px solid #ddd;
            border-radius: 6px;
            padding: 10px 12px;
            font-size: 16px;
            margin-right: 10px;
        }
        button {
            padding: 10px 20px;
            background-color: #007bff;
            color: white;
            border: none;
            border-radius: 6px;
            font-weight: bold;
            cursor: pointer;
            transition: background-color 0.2s;
        }
        button:hover {
            background-color: #0056b3;
        }
        ul { list-style: none; padding: 0; }
        li {
            background-color: #f9f9f9;
            padding: 12px 16px;
            margin-bottom: 8px;
            border-radius: 6px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Minha Lista de Tarefas</h1>
        <form method="POST">
            <label>Nova Tarefa:</label>
            <input type="text" name="tarefa" required>
            <button type="submit">Adicionar</button>
        </form>
        <h2>Tarefas Atuais:</h2>
        <ul>
            {% for tarefa in tarefas %}
                <li>{{ tarefa }}</li>
            {% endfor %}
        </ul>
    </div>
</body>
</html>
```

---

## 🧠 Próximos Passos

* Implementar as funções **Editar** (Update) e **Excluir** com rotas dedicadas.
* Adicionar um **banco de dados** (SQLite ou JSON) para salvar as tarefas de forma permanente.
* Criar um **arquivo CSS externo** para melhorar a organização.
* Inserir imagem ilustrativa no README após o deploy local.

---

📍 **Curso:** Programação em Python – SENAI São Caetano do Sul
👨‍💻 **Autor:** [Nando Mendes](https://github.com/nandomendes78)
📅 **Data:** Novembro de 2025
🔧 **Status:** Versão inicial (em ambiente local)

```

