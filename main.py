from pathlib import Path

from get_words_from_db_file import get_kobo_words_as_list, clean_words
from anki import get_existing_words


def main():
    database_path = Path(__file__).parent / "KoboReader.sqlite"
    deck_name = "Kobo Test"

    kobo_words = get_kobo_words_as_list(database_path)
    cleaned_words = clean_words(kobo_words)

    anki_words = get_existing_words(deck_name)

    new_words = []

    for word in cleaned_words:
        if word.casefold() not in anki_words:
            new_words.append(word)

    print(f"Words on Kobo: {len(cleaned_words)}")
    print(f"Words already in Anki: {len(anki_words)}")
    print(f"New words to import: {len(new_words)}")

    print("\nNew words:")
    for word in new_words:
        print(word)


if __name__ == "__main__":
    main()
