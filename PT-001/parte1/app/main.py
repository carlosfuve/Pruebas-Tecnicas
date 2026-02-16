from flask import Flask, jsonify, request
from db.database import init_db
from db.models.impago import Impago
from db.models.email import Email
from utils.validations import is_none, is_int, is_grater_zero, is_string, is_str_datetime
from datetime import datetime
from model.model import Model

MODEL = None

app = Flask(__name__)

def get_model() -> Model:
    """Inicializa el modelo solo una vez"""
    global MODEL
    if MODEL is None:
        MODEL = Model()
    return MODEL


@app.get('/email')
def get_emails():
    try:
        emails = Email.get_all_emails()
        emails_dict = [email.to_dict() for email in emails]
        return jsonify({"emails": emails_dict}), 200
    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500

@app.post('/classify-email')
def classify_email():
    try:
        data = request.get_json()

        """Valicación de los datos que recibe la petición"""
        client_id = data.get('client_id') 
        if is_none(client_id) or not is_int(client_id) or not is_grater_zero(client_id):
            return jsonify({"error": "Invalid request: missing required field 'client_id'"}), 400
        
        sent_date = data.get('sent_date')
        if is_none(sent_date) or not is_string(sent_date) or not is_str_datetime(sent_date):
            return jsonify({"error": "Invalid request: missing required field 'sent_date'"}), 400

        email_body = data.get('email_body')
        if is_none(email_body) or not is_string(email_body):
            return jsonify({"error": "Invalid request: missing required field 'email_body'"}), 400
    

        """Verificación de los usuarios que tienen impagos para filtrar sus emails"""
        sent_date_d = datetime.strptime(sent_date, '%Y-%m-%d %H:%M:%S').date()
        client_has_debt = Impago.has_outstanding_debts(client_id, sent_date_d)
        if client_has_debt:
            return jsonify({"error": "Client has outstanding debts"}), 403


        """Clasificación del email"""
        category = get_model().predict(email_body)

        return jsonify({"category": category}), 200
    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    try:
        init_db(app)
        print("Base de datos inicializada correctamente")
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        exit(1)
    
    app.run(host='0.0.0.0', port=8000, debug=True)