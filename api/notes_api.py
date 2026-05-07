from api.api_client import APIClient
from config.config import API_URL


class NotesAPI:

    def __init__(self):

        self.client = APIClient()

    def login(self, email, password):

        payload = {
            "email": email,
            "password": password
        }

        response = self.client.post(
            f"{API_URL}/users/login",
            payload
        )

        token = response.json()["data"]["token"]

        return token

    def get_notes(self, token):
        headers = {
            "x-auth-token": token
        }

        return self.client.get(
            f"{API_URL}/notes",
            headers
        )

    def delete_note(self, token, note_id):

        headers = {
            "x-auth-token": token
        }

        return self.client.delete(
            f"{API_URL}/notes/{note_id}",
            headers
        )
