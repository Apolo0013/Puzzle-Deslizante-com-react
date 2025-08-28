import json
path = r'C:\Users\apolo\OneDrive\Documentos\Programação\GitHub\puzzle\flask\rank.json'
def LenRankjson() -> list:
    dados = None
    with open(path, 'r') as file:
        dados = json.load(file)
    return dados

#dados: Nome: str | Tempo: int | Click: int
def AddRankJson(dados):
    conteudo = LenRankjson()
    conteudo.append(dados)
    with open(path, 'w') as file:
        json.dump(conteudo, file, indent=4)


print(AddRankJson({'Nome': "Apolonio GUilerm", "Tempo": 123, 'Click': 123}))