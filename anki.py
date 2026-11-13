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

    response.raise_for_status()
    return response.json()




def create_deck(deck_name):
    request_data = {
        "action": "createDeck",
        "version": 6,
        "params": {
            "deck": deck_name
        }
    }

    response = requests.post(
        ANKI_URL,
        json=request_data,
        timeout=10
    )

    response.raise_for_status()
    return response.json()



def add_flashcard(deck_name, word, definition):
    request_data = {
        "action": "addNote",
        "version": 6,
        "params": {
            "note": {
                "deckName": deck_name,
                "modelName": "Basic",
                "fields": {
                    "Front": word,
                    "Back": definition
                },
                "options": {
                    "allowDuplicate": False
                },
                "tags": ["kobo"]
            }
        }
    }

    
    response = requests.post(
        ANKI_URL,
        json=request_data,
        timeout=10
    )

    # raises exception
    response.raise_for_status()

    result = response.json()

    if result["error"] is not None:
        raise Exception(result["error"])

    return result["result"]







if __name__ == "__main__":
    deck_name = "Kobo Test"

    create_deck(deck_name)

    note_id = add_flashcard(
        deck_name,
        "Chicken",
        "Cute animal."
    )

    print(f"Successfully created note: {note_id}")