from db.database import db
from datetime import date

class Impago(db.Model):
    __tablename__ = 'impagos'
    id = db.Column(db.Integer, primary_key=True,autoincrement=True, nullable=False)
    client_id = db.Column(db.Integer,db.ForeignKey('clientes.id'), nullable=False)
    fecha_impago = db.Column(db.Date, nullable=False)

    @classmethod
    def has_outstanding_debts(cls, client_id: int, sent_date: date) -> bool:
        """Verifica si un cliente tiene impagos pendientes en o antes de una fecha"""
        impago = cls.query.filter(cls.client_id==client_id, cls.fecha_impago <= sent_date).first()
        return impago is not None