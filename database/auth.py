
from database.supabase_client import create_supabase_client


def sign_up(email, password, full_name):
    client = create_supabase_client()

    response = client.auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "data": {
                "full_name": full_name
            }
        }
    })

    return response


def sign_in(email, password):
    client = create_supabase_client()

    response = client.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    return client, response


def sign_out(client):
    client.auth.sign_out({"scope": "local"})
