from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

@app.get("/cep/{cep}")
def buscar_cep(cep: str):
    cep = cep.replace("-", "")

    if len(cep) != 8 or not cep.isdigit():
        raise HTTPException(status_code = 400, detail = "CEP inválido")

    url = f"https://viacep.com.br/ws/{cep}/json/"
    response = requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code = 500, detail = "Erro na consulta")

    data = response.json()
    if "erro" in data:
        raise HTTPException(status_code = 404, detail = "CEP não encontrado")

    return {
        "cep": data["cep"],
        "logradouro": data["logradouro"],
        "bairro": data["bairro"],
        "cidade": data["localidade"],
        "estado": data["uf"]
    }