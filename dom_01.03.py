import random
import string


print("Our tasks:\n"
      "1 - string compression\n"
      "2 - spam filter\n"
      "3 - genetic algorithm\n"
      "4 - transliterator\n"
      "5 - search for peaks in the list")

chosen_task = input("Choose task number: ")

if chosen_task == "1":

    def run_length_encoding(s):
        if not s:
            return ""

        encoded_string = []
        current_char = s[0]
        count = 1

        for char in s[1:]:
            if char == current_char:
                count += 1
            else:
                encoded_string.append(f"{current_char}{count}")
                current_char = char
                count = 1

        encoded_string.append(f"{current_char}{count}")

        return ''.join(encoded_string)

elif chosen_task == "2":

    def is_spam(email_text, bad_words):
        email_text_lower = email_text.lower()

        bad_word_count = 0
        for word in bad_words:
            bad_word_count += email_text_lower.count(word.lower())

        has_all_caps = any(word.isupper() for word in email_text.split())

        if bad_word_count > 3 or has_all_caps:
            return True

        return False


    bad_words = ["выигрыш", "подарок", "бесплатно"]
    email_text = "Поздравляем! ВЫИГРЫШ! Вы получили БЕСПЛАТНО подарок."

    result = is_spam(email_text, bad_words)
    print(result)

elif chosen_task == "3":

    def evolve_string(target):
        current = ''.join(random.choice(string.ascii_uppercase) for _ in range(len(target)))
        generations = 0

        while current != target:
            generations += 1
            new_string = list(current)

            for i in range(len(target)):
                if current[i] != target[i]:
                    new_string[i] = random.choice(string.ascii_uppercase)

            current = ''.join(new_string)

        return generations


    target_string = "PYTHON"
    generations_needed = evolve_string(target_string)
    print(f"Количество поколений: {generations_needed}")

elif chosen_task == "4":

    def transliterate(text):
        translit_dict = {
            'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd',
            'е': 'e', 'ё': 'yo', 'ж': 'zh', 'з': 'z', 'и': 'i',
            'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n',
            'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't',
            'у': 'u', 'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch',
            'ш': 'sh', 'щ': 'shch', 'ъ': '', 'ы': 'y', 'ь': '',
            'э': 'e', 'ю': 'yu', 'я': 'ya'
        }

        result = []

        for char in text:
            if char.lower() in translit_dict:
                if char.isupper():
                    result.append(translit_dict[char.lower()].capitalize())
                else:
                    result.append(translit_dict[char])
            else:
                result.append(char)

        return ''.join(result)


    text = "Привет, как дела? У меня 2 собаки и 1 кот!"
    transliterated_text = transliterate(text)
    print(transliterated_text)

elif chosen_task == "5":

    def find_peaks(values):
        peaks = []

        for i in range(1, len(values) - 1):
            if values[i] > values[i - 1] and values[i] > values[i + 1]:
                peaks.append(values[i])

        return peaks


    data = [1, 5, 2, 7, 3]
    peaks = find_peaks(data)
    print("Пики:", peaks)