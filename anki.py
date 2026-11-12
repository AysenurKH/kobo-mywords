import requests

ANKI_URL = "http://127.0.0.1:8765"

def get_deck_names():
    request_data = {
        "action": "deckNames",
        "version": 6
    }

    response = requests.post(
        ANKI_URL,
        json=request_data,
        timeout=10
    )

    return response.json()


result = get_deck_names()
print(result)