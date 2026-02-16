import pandas as pd
import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 120


def process_email(email):
    json_email = {
        "client_id": email.get("client_id"),
        "sent_date": email.get("fecha_envio"),
        "email_body": email.get("email"),
    }
    response = requests.post(
        url=BASE_URL + "/classify-email", json=json_email, timeout=TIMEOUT
    )

    if response.status_code == 200:
        return {
            "id": email.get("id"),
            "category": response.json().get("category"),
            "email_body": email.get("email"),
        }

    return None


def main():
    try:
        """Petición para obtener todos los emails de la base de datos para posteriormente clasificarlos"""
        response = requests.get(url=BASE_URL + "/email")

        if response.status_code != 200:
            raise Exception("Error al obtener los emails")

        emails = response.json().get("emails")

        dataset = []
        """
        Proceso de clasificaciones de cada email.
        En el caso que la API devuelva una categoria, se añade a la lista para su posterior transformación a csv
        """
        for email in emails:
            processed_email = process_email(email)
            if processed_email is not None:
                dataset.append(processed_email)

        """Transformar la lista a un archivo .csv"""
        df = pd.DataFrame(dataset)
        df.to_csv("predicciones.csv", index=False)

    except Exception as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
