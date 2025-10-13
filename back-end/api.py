from fastapi import FastAPI
import funcao

#Roda fastapi = python -m uvicorn api:app --reload

#Testar as rotas no fastapi
# /docs > documentação Swagger
# /redoc > Documentação Redoc

app = FastAPI(title="Gerenciador de filmes")

#GET > Pegar/Listar
#POST > Enviar/Cadastrar
#PUT > Aualizar
#DELETE > Deletar

#API sempre retorna dados em JSON (Chave: Valor)

@app.get("/")
def home():
    return {"Mensagem": "Bem-vido ao gerenciador de filmes"}


@app.get("/filmes")
def catalogo():
    filmes = funcao.listar_movies()
    lista = []
    for filme in filmes:
        lista.append( {
             "id": filme[0],
            "titulo": filme[1],
            "genero": filme[2],
            "ano": filme[3],
            "avaliacao": filme[4]
            } )
    return {"filmes": lista}
        