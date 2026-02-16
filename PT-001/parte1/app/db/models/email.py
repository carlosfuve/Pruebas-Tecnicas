from db.database import db
from typing import Dict, Any, List

class Email(db.Model):
    __tablename__ = 'emails'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True, nullable=False)
    fecha_envio = db.Column(db.DateTime, nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    email = db.Column(db.String(4000), nullable=False)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'fecha_envio': self.fecha_envio.strftime("%Y-%m-%d %H:%M:%S"),
            'client_id': self.client_id,
            'email': self.email
        }

    @classmethod
    def get_all_emails(cls) -> List['Email']:
        """Devuelve todos los emails de la base de datos"""
        return cls.query.all()