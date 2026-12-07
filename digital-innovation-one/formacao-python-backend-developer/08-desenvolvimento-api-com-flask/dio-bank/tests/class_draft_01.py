# from flask import Flask, url_for, request

# app = Flask(__name__)


# @app.route("/olamundo/<string:usuario>/<int:idade>/<float:altura>")
# def hello_world(usuario, idade, altura):

#     print(idade)
#     print(f'tipo da variável idade: {type(idade)}')
#     print(f'tipo da variável usuário: {type(usuario)}')
#     print(f'tipo da variável altura: {type(altura)}')
    
#     return {
#         "Usuário": usuario,
#         "Idade": idade,
#         "Altura": altura,
#     }
    
        

# @app.route("/bemvindo")
# def bem_vindo():
#     return {
#         "message": "Seja bem vindo!"
#     }


# @app.route("/projects/")
# def projects():
#     return "The project page"

# @app.route("/about", methods=["GET", "POST"])
# def about():
#     if request.method == "GET":
#         return "This is a GET"
#     else:
#         return "This is a POST"
#     return "The about page"


# with app.test_request_context():
#     print(url_for("bem_vindo"))
#     print(url_for("projects"))
#     print(url_for("about", next="/"))
#     print(url_for("hello_world", usuario="Matheus", idade=22, altura=1.75))



# if __name__ == "__main__":
#     app.run(debug=True)