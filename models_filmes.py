from db import db

class Personagem(db.Model):
    __tablename__ = 'personagens'

    # Identificador único na galáxia
    id = db.Column(db.Integer, primary_key=True)
    
    # Atributos temáticos
    nome = db.Column(db.String(80), nullable=False)
    especie = db.Column(db.String(80), nullable=False)  # Ex: Humano, Wookiee, Droide
    afiliacao = db.Column(db.String(80), nullable=False) # Ex: Aliança Rebelde, Império
    planeta_origem = db.Column(db.String(80), nullable=False)
    usa_forca = db.Column(db.Boolean, nullable=False, default=False) # Se é sensível à Força

    def json(self):
        """
        Retorna uma representação em dicionário para ser enviada via JSON.
        """
        return {
            'id': self.id,
            'nome': self.nome,
            'especie': self.especie,
            'afiliacao': self.afiliacao,
            'planeta_origem': self.planeta_origem,
            'usa_forca': self.usa_forca
        }