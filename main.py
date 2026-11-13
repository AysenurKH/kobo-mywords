from pathlib import Path

from get_words_from_db_file import get_kobo_words_as_list, clean_words
from anki import get_existing_words, add_flashcard, create_deck
from dictionary import get_word_definitions, format_definitions_for_anki



def main():
    database_path = Path(__file__).parent / "KoboReader.sqlite"
    deck_name = "Kobo Test"

    # Step 1: Read and clean Kobo words
    kobo_words = get_kobo_words_as_list(database_path)
    cleaned_words = clean_words(kobo_words)

    # Step 2: Find existing Anki words
    create_deck(deck_name)
    anki_words = get_existing_words(deck_name)

    # Step 3: Find new words
    new_words = [
        word for word in cleaned_words
        if word.casefold() not in anki_words
    ]

    new_words = [
    "aberration",
    "abhorrent",
    "ambivalent",
    "ephemeral",
    "propounded"
]

    print(f"Words on Kobo: {len(cleaned_words)}")
    print(f"Words already in Anki: {len(anki_words)}")
    print(f"New words to import: {len(new_words)}")

    if not new_words:
        print("No new words to import!")
        return

    # Step 4: Confirm before importing
    confirmation = input("\nDo you want to import new words? (y/n): ")

    if confirmation.strip().lower() != "y":
        print("Import cancelled.")
        return

    # Step 5: Import words
    successful = 0
    failed_words = []

    for word in new_words:
        try:
            print(f"\nProcessing: {word}")

            # Dictionary API -> Python list
            definitions = get_word_definitions(word)

            if not definitions:
                print(f"No definitions found for {word}")
                failed_words.append(word)
                continue

            # Pyhton list -> HTML str
            formatted_back = format_definitions_for_anki(definitions)

            # HTML str -> Anki note
            note_id = add_flashcard(deck_name, word, formatted_back)

            print(f"Created note: {note_id}")
            successful += 1

        except Exception as error:
            print(f"Error importing {word}: {error}")
            failed_words.append(word)

    # Step 6: Print summary
    print("\n--- Import Summary ---")
    print(f"Successfully imported: {successful}")
    print(f"Failed or skipped: {len(failed_words)}")

    if failed_words:
        print("\nWords that could not be imported:")
        for word in failed_words:
            print(f"- {word}")



if __name__ == "__main__":
    main()
