import re
from collections import Counter



print("Our tasks:\n"
      "1 - reads text from a file\n"
      "2 - forbidden words\n"
      "3 - the score is less than three points\n"
      "4 - the sum of all numbers recorded in the file\n"
      "5 - the Caesar cipher")

chosen_task = input("Choose task number: ")

if chosen_task == "1":

    def most_frequent_word_with_count(line: str):
        words = re.findall(r"\w+", line.lower())
        if not words:
            return ""
        counts = Counter(words)
        most_common_word, freq = counts.most_common(1)[0]
        return f"{most_common_word}: {freq}"


    def process_file(input_path: str, output_path: str):
        with open(input_path, "r", encoding="utf-8") as fin, \
                open(output_path, "w", encoding="utf-8") as fout:
            for line in fin:
                line = line.rstrip("\n")
                result = most_frequent_word_with_count(line)
                fout.write(result + "\n")

    input_path = "input.txt"
    output_path = "output.txt"

elif chosen_task == "2":

    def load_stop_words(filename):
        with open(filename, 'r', encoding='utf-8') as file:
            stop_words = file.read().strip().split()
        return set(stop_words)


    def censor_text(text, stop_words):

        def replace(match):
            return '*' * len(match.group(0))

        pattern = re.compile(r'\b(' + '|'.join(re.escape(word) for word in stop_words) + r')\b', re.IGNORECASE)
        return pattern.sub(replace, text)


    def main():
        filename = input("Введите название текстового файла: ")
        stop_words = load_stop_words('stop_words.txt')

        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()

            censored_content = censor_text(content, stop_words)

            print(censored_content)

        except FileNotFoundError:
            print(f"Ошибка: файл '{filename}' не найден.")
        except Exception as e:
            print(f"Ошибка: {e}")


    if __name__ == "__main__":
        main()

elif chosen_task == "3":

    def find_students_below_threshold(filename, threshold=3):
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                for line in file:
                    parts = line.strip().split()
                    if len(parts) < 3:
                        print("Некорректная запись:", line.strip())
                        continue

                    last_name = parts[0]
                    first_name = parts[1]
                    try:
                        grade = float(parts[2])
                    except ValueError:
                        print("Некорректная оценка:", parts[2])
                        continue

                    if grade < threshold:
                        print(f"{last_name} {first_name} - Оценка: {grade}")

        except FileNotFoundError:
            print(f"Ошибка: файл '{filename}' не найден.")
        except Exception as e:
            print(f"Ошибка: {e}")


    def main():
        filename = input("Введите название текстового файла: ")
        find_students_below_threshold(filename)


    if __name__ == "__main__":
        main()

elif chosen_task == "4":

    def sum_numbers_in_file(filename):
        total_sum = 0

        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                numbers = re.findall(r'\d+', content)
                total_sum = sum(int(num) for num in numbers)

        except FileNotFoundError:
            print(f"Ошибка: файл '{filename}' не найден.")
        except Exception as e:
            print(f"Ошибка: {e}")

        return total_sum


    def main():
        filename = input("Введите название текстового файла: ")
        result = sum_numbers_in_file(filename)
        print("Сумма всех чисел в файле:", result)


    if __name__ == "__main__":
        main()

elif chosen_task == "5":

    def caesar_cipher(text, shift):
        encrypted_text = []
        for char in text:
            if char.isalpha():
                shift_base = ord('a') if char.islower() else ord('A')
                encrypted_char = chr((ord(char) - shift_base + shift) % 26 + shift_base)
                encrypted_text.append(encrypted_char)
            else:
                encrypted_text.append(char)
        return ''.join(encrypted_text)


    def encrypt_file(input_file):
        with open(input_file, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        encrypted_lines = []
        for i, line in enumerate(lines):
            shift = i + 1
            encrypted_line = caesar_cipher(line.strip(), shift)
            encrypted_lines.append(encrypted_line)

        return encrypted_lines


    input_file = 'input.txt'
    encrypted_lines = encrypt_file(input_file)

    for line in encrypted_lines:
        print(line)