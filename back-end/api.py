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