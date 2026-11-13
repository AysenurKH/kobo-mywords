from pathlib import Path

from get_words_from_db_file import get_kobo_words_as_list, clean_words, normalize_word
from anki import get_existing_words, add_flashcard, create_deck
from dictionary import lookup_word, format_definitions_for_anki
from html import escape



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
 #   new_words = [
  #  word for word in cleaned_words
   # if normalize_word(word) not in anki_words
#]
    new_words = [
    "propounded",
    "euphemisms",
    "blundering",
    "brougham.",
    "Coriolis effect"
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

            result = lookup_word(word)

            if result is None:
                print(f"No definitions found for {word}")
                failed_words.append(word)
                continue

            formatted_back = format_definitions_for_anki(result["definitions"])

            dictionary_word = result["dictionary_word"]

            if dictionary_word.casefold() != word.casefold():
                label = (
                    f'<div style="font-size: 13px; color: gray;">'
                    f'Dictionary form: {escape(dictionary_word)}'
                    f'</div>'
                )
                formatted_back = label + formatted_back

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
        save_unresolved_words(failed_words)


# we create txt file with the word that could not be imported
def save_unresolved_words(words):
    output_path = Path(__file__).parent / "unresolved_words.txt"

    # with open() opens the file in write mode, with keyword ensures the file is closed when done
    with open(output_path, "w", encoding="utf-8") as file:
        for word in words:
            file.write(word + "\n")

    print(f"Unresolved words saved to: {output_path}")



if __name__ == "__main__":
    main()
