from models.models_personagem import Personagem
from db import db
import json
from flask import make_response, request

def get_personagens():
    # Busca todos os personagens da galáxia
    personagens = Personagem.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de personagens da galáxia.',
            'dados': [p.json() for p in personagens]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def get_personagem_by_id(personagem_id):
    # Procura um personagem específico pela Força (ID)
    personagem = Personagem.query.get(personagem_id)
    if personagem:
        response = make_response(
            json.dumps({
                'mensagem': 'Personagem localizado nos registros da Ordem.',
                'dados': personagem.json()
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({
                'mensagem': 'Este não é o personagem que você está procurando.', 
                'dados': {}
            }, ensure_ascii=False),
            404
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    
def create_personagem(personagem_data):
    # Treina um novo Padawan ou recruta para a Aliança
    novo_personagem = Personagem(
        nome=personagem_data['nome'],
        especie=personagem_data['especie'],
        afiliacao=personagem_data['afiliacao'],  # Ex: Jedi, Sith, Rebelde
        planeta_origem=personagem_data['planeta_origem'],
        usa_forca=personagem_data['usa_forca']   # Booleano
    )
    db.session.add(novo_personagem)
    db.session.commit()
    
    response = make_response(
        json.dumps({
            'mensagem': 'Novo aliado (ou inimigo) registrado com sucesso.',
            'personagem': novo_personagem.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response