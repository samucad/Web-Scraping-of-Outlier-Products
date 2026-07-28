usuarios = [
    {"nome": "Ana", "idade": 25, "cidade": "São Paulo"},
    {"nome": "Bruno", "idade": 30, "cidade": "Belo Horizonte"},
    {"nome": "Carla", "idade": 22, "cidade": "Rio de Janeiro"}
]

usuarios.sort(key=lambda x: x['idade'])

print(usuarios)