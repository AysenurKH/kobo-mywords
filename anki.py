import requests
from dictionary import get_word_definitions, format_definitions_for_anki
from get_words_from_db_file import normalize_word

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




def get_existing_words(deck_name):
    # First request: Find all notes in the deck
    request_data = {
        "action": "findNotes",
        "version": 6,
        "params": {
            "query": f'deck:"{deck_name}"'
        }
    }

    response = requests.post(
        ANKI_URL,
        json=request_data,
        timeout=10
    )
    response.raise_for_status()

    result = response.json()

    if result["error"] is not None:
        raise Exception(result["error"])

    note_ids = result["result"]

    if not note_ids:
        return set()

    # Second request: Get information about the notes
    request_data = {
        "action": "notesInfo",
        "version": 6,
        "params": {
            "notes": note_ids
        }
    }

    response = requests.post(
        ANKI_URL,
        json=request_data,
        timeout=10
    )
    response.raise_for_status()

    result = response.json()

    if result["error"] is not None:
        raise Exception(result["error"])

    notes = result["result"]

    existing_words = set()

    for note in notes:
        fields = note["fields"]

        if "Front" in fields:
            word = fields["Front"]["value"]
            existing_words.add(normalize_word(word))

    return existing_words




if __name__ == "__main__":
    deck_name = "Kobo Test"
    word = "coffee"

    # Create the deck if it doesn't already exist
    create_deck(deck_name)

    # Retrieve definitions from the dictionary API
    definitions = get_word_definitions(word)

    if definitions:
        # Convert definitions into HTML for Anki
        formatted_back = format_definitions_for_anki(definitions)

        # Create the flashcard
        note_id = add_flashcard(
            deck_name,
            word,
            formatted_back
        )

        print(f"Created flashcard for '{word}'")
        print(f"Anki note ID: {note_id}")

    else:
        print(f"No definitions found for '{word}'")