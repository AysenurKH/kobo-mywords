import sqlite3



def get_kobo_words_as_list(database_path):


    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    cursor.execute("SELECT Text FROM WordList;")

    words = cursor.fetchall()
    list_of_words = [word[0] for word in words]

    connection.close()

    return list_of_words



def clean_words(words):
    cleaned_words = []
    seen_words = set()

    for word in words:
        cleaned_word = word.strip().strip(".,!?;:")
        normalized_word = normalize_word(word)

        if normalized_word and normalized_word not in seen_words:
            cleaned_words.append(cleaned_word)
            seen_words.add(normalized_word)

    return cleaned_words


def normalize_word(word):
    return word.strip().strip(".,!?;:").casefold()


#get_kobo_words_as_list(database_path="C:\\Users\\Aysenur\\Desktop\\Kobo My Words\\python version\\KoboReader.sqlite")

database_path = "C:\\Users\\Aysenur\\Desktop\\Kobo My Words\\python version\\KoboReader.sqlite"

kobo_words = get_kobo_words_as_list(database_path)

cleaned_words = clean_words(kobo_words)

print(f"Original words: {len(kobo_words)}")
print(f"Cleaned words: {len(cleaned_words)}")

print(cleaned_words[:10])