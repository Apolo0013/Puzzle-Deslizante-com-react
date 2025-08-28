import json


def LenRankjson():
    dados = None
    with open('rank.json', 'r') as file:
        dados = json.load(file)
    return dados

#dados: Nome: str | Tempo: int | Click: int
def AddRankJson(dados):
    date = LenRankjson()
    date.append(dados)
    with open('rank.json', 'w') as file:
        json.dump(date, file, indent=4)


#pegar daddos do banco.json
def GetDateBanco():
    try:
        with open('banco.json', 'r') as file:
            return json.load(file)
    except:
        return 'error_contato_banco'
    else: 
        return True


#essa funcao tem como funcao buscar os nome presente no nosso banco de dados, ou seja se esta registrado
def FindNameDate(nome):
    date = GetDateBanco()

    for info in date:
        print(info)
        if info['nome'] == nome:
            return True
    return False


#essa funcao vai registrar o mesmo pae.
def RegisterUser(dados):
    afterdados = GetDateBanco() # pegando o banco de dados inteiro
    afterdados.append(dados) # add o novo dados, ou seja o usuario pae.
    try:
        with open('banco.json', 'w') as file:
            json.dump(afterdados, file, indent=4)
    except Exception as error:
        return False
    else:
        return True
    

def VerificarPlayerRegistrado(nome, senha):
    return True
    date = GetDateBanco()
    if date == 'error_contato_banco':
        return 'error_contato_banco'
    for info in date:
        if info['nome'] == nome and info['senha'] == senha:
            return True
    return False