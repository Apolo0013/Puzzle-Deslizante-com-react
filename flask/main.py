from flask import Flask,request, jsonify
from flask_cors import CORS
from funcoes import *

app = Flask(__name__)
CORS(app)

# Rota principal
@app.route('/GetListRank', methods=["GET"])
def retornalistaRoute():
    lista = LenRankjson()
    return jsonify({'lista': lista})


@app.route('/AddPlayerDados', methods=['GET',"POST"])
def AddPlayerDadosRoute():
    dados = request.get_json()
    AddRankJson(dados)
    return jsonify({'lista': []}), 201


@app.route('/RegisterUser', methods=["GET", "POST"])
def RegistrarUserRoute():
    dados = request.get_json()
    nomejaemUso = FindNameDate(dados['nome'])
    if nomejaemUso: #se o nome ja estive em uso:
        return {'error': 'nome_repetido', 'sucesso': False}, 201
    #se ele nao foi registrado vamos registrar
    else:
        #add ele no banco de dados
        #ele retorna o valor booleano, depende, se da certo, True senao False
        sucesso = RegisterUser(dados)
        if sucesso: #deu certo em registrar o mesmo?
            return {'error': 'nenhum', 'sucesso': 'registrado'}, 201
        else: #deu errado em registrar o mesmo?
            return {'error': 'falha_em_regitrar', 'sucesso': "nao_registrado"}, 201

@app.route('/LogarUser', methods=['GET','POST'])
def LogarUsuario():
    dados = request.get_json()
    nome = dados['nome']
    senha = dados['senha']
    registrado = VerificarPlayerRegistrado(nome, senha)
    # se de algum com contato com banco de dados
    if registrado == 'error_contato_banco': 
        return {'error': 'error_contato_banco', 'status': 'nao_logado'}
    # se nao rolou nada de errado com banco de dados
    # e o retorno do registrar for true, que dizer que sim.
    # o usuario esta registrado.
    elif registrado:
        return {'error': 'nenhum', 'status': 'logado'}
    # caso ao contrario, o usuario nao esteve registrado.
    elif not registrado:
        return {'error': 'nao_registrado', 'status': 'nao_logado'}

if __name__ == '__main__':
    app.run(debug=True)  # roda em localhost:5000
