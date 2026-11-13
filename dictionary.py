import requests
from html import escape
from lemminflect import getAllLemmas
# Lemmatization means finding the dictionary form of a word.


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



def lookup_word(word):
    # First try the original word
    definitions = get_word_definitions(word)

    if definitions:
        return {
            "original_word": word,
            "dictionary_word": word,
            "definitions": definitions
        }

    # Only try lemmatization for single word words
    if " " in word:
        return None

    possible_lemmas = getAllLemmas(word)
    # tried set prevents repeated dictionary requests for the same candidate
    tried = {word.casefold()}

    for lemmas in possible_lemmas.values():
        for lemma in lemmas:
            if lemma.casefold() in tried:
                continue

            tried.add(lemma.casefold())

            definitions = get_word_definitions(lemma)

            if definitions:
                return {
                    "original_word": word,
                    "dictionary_word": lemma,
                    "definitions": definitions
                }

    return None



if __name__ == "__main__":
    print(getAllLemmas("propounded"))
