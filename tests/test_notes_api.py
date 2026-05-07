import requests


def test_get_notes_api():

    # LOGIN API

    login_url = (
        "https://practice.expandtesting.com/notes/api/users/login"
    )

    login_payload = {
        "email": "sarithakethavath348@gmail.com",
        "password": "saritha122004"
    }

    login_response = requests.post(
        login_url,
        json=login_payload
    )

    assert login_response.status_code == 200

    token = login_response.json()["data"]["token"]

    print("TOKEN GENERATED")

    # GET NOTES API

    notes_url = (
        "https://practice.expandtesting.com/notes/api/notes"
    )

    headers = {
        "x-auth-token": token
    }

    notes_response = requests.get(
        notes_url,
        headers=headers
    )

    assert notes_response.status_code == 200

    print("GET NOTES API SUCCESSFUL")

    print(notes_response.json())