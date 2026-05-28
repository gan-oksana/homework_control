import time
import random
import matplotlib.pyplot as plt
import os.path

import telebot
from random import randint, choice
from PIL import Image


print("Our tasks:\n"
      "1 - class Soda\n"
      "2 - class Math"
    )

chosen_task = input("Choose task number: ")

if chosen_task == "1":

    # 1. Bubble Sort
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr


    # 2. Selection Sort
    def selection_sort(arr):
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[min_idx] > arr[j]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr


    # 3. Insertion Sort
    def insertion_sort(arr):
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and key < arr[j]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr


    # 4. Merge Sort
    def merge_sort(arr):
        if len(arr) > 1:
            mid = len(arr) // 2
            left_half = arr[:mid]
            right_half = arr[mid:]

            merge_sort(left_half)
            merge_sort(right_half)

            i = j = k = 0
            while i < len(left_half) and j < len(right_half):
                if left_half[i] < right_half[j]:
                    arr[k] = left_half[i]
                    i += 1
                else:
                    arr[k] = right_half[j]
                    j += 1
                k += 1

            while i < len(left_half):
                arr[k] = left_half[i]
                i += 1
                k += 1

            while j < len(right_half):
                arr[k] = right_half[j]
                j += 1
                k += 1
        return arr


    # 5. Quick Sort
    def quick_sort(arr):
        if len(arr) <= 1:
            return arr
        else:
            pivot = arr[len(arr) // 2]
            left = [x for x in arr if x < pivot]
            middle = [x for x in arr if x == pivot]
            right = [x for x in arr if x > pivot]
            return quick_sort(left) + middle + quick_sort(right)


    # Сравнительный анализ
    def measure_sort_time(sort_func, data):
        start_time = time.time()
        sorted_data = sort_func(list(data))
        end_time = time.time()
        return end_time - start_time


    # Генерация данных

    small_list_size = 1000
    large_list_size = 100000
    small_data = [random.randint(0, small_list_size) for _ in range(small_list_size)]
    large_data = [random.randint(0, large_list_size) for _ in range(large_list_size)]
    # Список алгоритмов для тестирования
    sort_algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
    }

    # Измерение времени для маленьких списков
    small_times = {}
    print("---Измерение времени для маленьких списков---")
    for name, func in sort_algorithms.items():
        time_taken = measure_sort_time(func, small_data)
        small_times[name] = time_taken
        print(f"{name}: {time_taken:.6f} секунд")

    # Измерение времени для больших списков
    large_times = {}
    print("\n---Измерение времени для больших списков---")
    for name, func in sort_algorithms.items():
        time_taken = measure_sort_time(func, large_data)
        large_times[name] = time_taken
        print(f"{name}: {time_taken:.6f} секунд")

    # Визуализация

    # Маленькие списки
    plt.figure(figsize=(12, 6))
    plt.bar(large_times.keys(), large_times.values(), color='lightcoral')
    plt.title('Время сортировки для больших списков({} элементов)'.format(large_list_size))
    plt.ylabel('Время (секунды)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

    # Анализ и выводы
    print("\n--Выводы--")
    print("\nСравнение производительности:")
    print("\nМаленькие списки:")
    for name, t in sorted(small_times.items(), key=lambda item: item[1]):
        print(f"-{name}: {t:.6f} сек (лучшее)")
    print("\nБольшие списки:")
    for name, t in sorted(large_times.items(), key=lambda item: item[1]):
        print(f"-{name}: {t:.6f} сек (лучшее)")

    print("\nОбщие выводы:")
    print("Сортировки с квадратичной сложностью (0(n^2))**: Bubble sort, Selection Sort, Insertion Sort")
    print("На больших списках их производительность резко падает, становясь очень медленными")
    print("Insertion Sort показал себя лучше других на маленьких списках")
    print("Bubble Sort и Selection Sort наиболее медленные и редко используются для больших объемов данных")
    print("Сортировки с логарифмической сложностью (0(n log n))**: Merge Sort, Quick Sort")


elif chosen_task == "2":


    TOKEN = "**********"

    BUTTON_QUOTE= "Цитата"
    BUTTON_ADVICE="Совет"

    USER_CURRENT_IMAGE_PATH = {}

    bot = telebot.TeleBot(TOKEN)


    def create_menu():
        keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

        button_quote = telebot.types.KeyboardButton(BUTTON_QUOTE)
        button_advice = telebot.types.KeyboardButton(BUTTON_ADVICE)

        keyboard.add(button_quote,button_advice)

        return keyboard


    def create_filters_keyboard():

        keyboard = telebot.types.InlineKeyboardMarkup()

        button_gray_filter = telebot.types.InlineKeyboardButton(
            text="Черно-белый",
            callback_data="filter_grayscale"
        )

        keyboard.add(button_gray_filter)
        return keyboard

    def apply_grayscale_filter(source_path, result_path):
        image = Image.open(source_path).convert("RGB")

        width, height = image.width, image.height
        for i in range(width):
            for j in range(height):
                r, g, b = image.getpixel((i, j))
                gray = (r + g + b) // 3
                image.putpixel((i, j), (gray, gray, gray))


        image.save(result_path)


    def arrange_folders():
        if not os.path.exists("origins"):
            os.mkdir("origins")

        if os.path.exists("results"):
            os.mkdir("results")


    @bot.message_handler(commands=['start', 'help', 'image' ])
    def handle_start(message):
        bot.send_message(
            message.chat.id,
            "Привет! Я простой учебный бот! \n Мои команды: \n"
            "/start - начать диалог\n"
            "/help - показать это сообщение\n"
            "/random_number - генерация случайных чисел\n"
            "Или отправь мне фото для наложения фильтра!\n",
            reply_markup=create_menu()
        )

    @bot.message_handler(commands=['random_number'])
    def generate_random_number(message):
        answer = randint(1, 10)

        result = f"Выпало: {answer}"

        bot.send_message(
            message.chat.id,
            result,
            reply_markup=create_menu()
        )

    @bot.message_handler(func=lambda message: message.text == BUTTON_QUOTE)
    def handle_button_quote(message):
        quotes = [
            'Не позволяйте страху сломать ваши мечты',
            'Путь к успеху всегда строится на трудных решениях',
            'Счастье — это не состояние, а способ мышления',
            'Самое великое искусство — это умение жить',
            'Не бойтесь делать ошибки. Ошибки — это доказательство того, что вы пытаетесь'
        ]

        quote = choice(quotes)

        bot.send_message(
            message.chat.id,
            quote,
            reply_markup = create_menu()
        )


    @bot.message_handler(func=lambda message: message.text == BUTTON_ADVICE)
    def handle_button_advice(message):
        advices = [
            'Чаще всего ваша первая мысль будет правильной. Доверьтесь своим инстинктам!',
            'Планируйте свой день: составьте список задач и следуйте ему',
            'Делите большие задачи на более мелкие и достижимые этапы',
            'Регулярно занимайтесь тем, что приносит вам радость, будь то хобби или общение с близкими',
            'Заводите новые знакомства — это может открыть вам неожиданные двери и возможности'
        ]

        advice = choice(advices)

        bot.send_message(
            message.chat.id,
            advice,
            reply_markup = create_menu()
        )


    @bot.message_handler(content_types=['text'])
    def handle_any_text(message):
        bot.send_message(
            message.chat.id,
            "Я вас не понял :(Используйте команды /start, /help или /image"
        )


    @bot.message_handler(content_types=["photo"])
    def handle_photo(message):
        arrange_folders()

        chat_id = message.chat.id
        photo_info = message.photo[len(message.photo)-1]

        file_info = bot.get_file(photo_info.file_id)

        #bytes in RAM
        downloaded_file = bot.download_file(file_info.file_path)

        image_path = f"origins/{chat_id}_orig.jpg"

        #image file on disk

        with open(image_path, "wb") as image_file:
            image_file.write(downloaded_file)

        USER_CURRENT_IMAGE_PATH[chat_id] = image_path

        bot.send_message(
            chat_id,
            "Фото получено, выберите фильтр",
        reply_markup = create_filters_keyboard()
        )

    @bot.callback_query_handler(func=lambda call: True)
    def hangle_callback(call):
        callback_data = call.data
        chat_id = call.message.chat.id

        if callback_data.startswith("filter"):
            if chat_id not in USER_CURRENT_IMAGE_PATH:
                bot.answer_callback_query(call.id, "Сначала отправьте картинку!")
                return

            source_path = USER_CURRENT_IMAGE_PATH[chat_id]
            result_path = f"results/{chat_id}_pic.jpg"

            apply_grayscale_filter(source_path, result_path)

            with open(result_path, "rb") as image_file:
                bot.send_photo(
                    chat_id,
                    image_file,
                    caption = "Готово!",
                    reply_markup=create_menu()
                )

            USER_CURRENT_IMAGE_PATH.pop[chat_id]
            return


    bot.infinity_polling()
