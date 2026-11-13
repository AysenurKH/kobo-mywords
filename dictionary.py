import requests
from html import escape


# https://api.dictionaryapi.dev/api/v2/entries/en/<word>
DICTIONARY_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/"


def get_word_data(word):

    response = requests.get(
        DICTIONARY_URL + word,
        timeout=10
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()
    return response.json()



def get_word_definitions(word):
    word_data = get_word_data(word)

    if word_data is None:
        return None

    all_definitions = []

    # looping through possible multiple dict. entries for one word
    for entry in word_data:
        # looping through word groups: ver, noun, adj ...
        for meaning in entry["meanings"]:
            part_of_speech = meaning["partOfSpeech"]

            #looping through definitions in each group: noun1, noun2, noun3 ...
            for item in meaning["definitions"]:
                definition = item["definition"]
                example = item.get("example")

                all_definitions.append({
                    "part_of_speech": part_of_speech,
                    "definition": definition,
                    "example": example
                })

    return all_definitions




def format_definitions_for_anki(definitions):
    html_parts = [
    '<div style="text-align: left; font-size: 15px; line-height: 1.35;">']

    current_part_of_speech = None
    number = 0

    for item in definitions:
        part_of_speech = item["part_of_speech"]

        if part_of_speech != current_part_of_speech:
            current_part_of_speech = part_of_speech
            number = 0

            html_parts.append(
                f'<h3 style="margin-bottom: 10px;">'
                f'{escape(part_of_speech.title())}</h3>'
            )

        number += 1

        html_parts.append(
            f'<div style="margin-bottom: 8px;">'
            f'{number}. {escape(item["definition"])}'
            f'</div>'
        )

        if item["example"]:
            html_parts.append(
                f'<div style="margin: 0 0 12px 20px; '
                f'font-size: 0.9em; color: gray;">'
                f'<i>Example: {escape(item["example"])}</i>'
                f'</div>'
            )

    html_parts.append("</div>")

    return "\n".join(html_parts)







if __name__ == "__main__":
    word = "slug"

    definitions = get_word_definitions(word)

    if definitions:
        print(f"Found {len(definitions)} definitions for '{word}'")

        formatted_back = format_definitions_for_anki(definitions)

        print(formatted_back)
    else:
        print(f"No definitions found for '{word}'")
