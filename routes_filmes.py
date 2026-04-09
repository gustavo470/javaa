from flask import Blueprint, request
from controllers.personagens_controllers import get_personagens, create_personagem, get_personagem_by_id

# Blueprint renomeado para o tema da galáxia
personagem_routes = Blueprint('personagem_routes', __name__)

@personagem_routes.route('/personagens', methods=['GET'])
def personagens_get():
    # Rota para listar todos os habitantes da galáxia
    return get_personagens()

@personagem_routes.route('/personagens/<int:personagem_id>', methods=['GET'])
def personagem_get_by_id(personagem_id):
    # Rota para buscar um personagem específico pelo ID (ex: 1 para Luke Skywalker)
    return get_personagem_by_id(personagem_id)

@personagem_routes.route('/personagens', methods=['POST'])
def personagens_post():
    # Rota para registrar um novo personagem na base de dados
    return create_personagem(request.json)