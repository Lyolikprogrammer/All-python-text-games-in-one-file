import random
import sys
import threading
import time
print("Загруженны библиотеки: random, sys, threading, и time")
try:
    print("Загружаю библиотеку winsound")
    import winsound
    WINSOUND_ACTIVE = True
except ImportError:
    WINSOUND_ACTIVE = False
    print("winsound будет отключён по причине: ТЫ НЕ НА ВИНДЕ")
    while True:
        try:
            loading_download_libary = int(input("Если у вас ОС Windows то попробуйте сдледущее\n 1.Повторить загрузку\n 2.Отменить Загрузку (После отмены, некоторые функции не будут работать)\nНО, если после того, как вы несколько раз попытались загрузить библиотеку, вам лучше выбрать вариант 2 "))
            if loading_download_libary == 1:
                try:
                    import winsound
                    WINSOUND_ACTIVE = True
                except ImportError:
                    print("Библиотека не загружена!")
                    WINSOUND_ACTIVE = False
            elif loading_download_libary == 2:
                sys.stdout.flush()
                break
            else:
                print("Пожалуйста, выберите что то одно: 1 или 2")
        except ValueError:
            print("Ошибка! Выбор не может быть буквами и символами")

try:
    print("Загружаю библиотеку: os")
    import os
    OS_ACTIVE = True
except ImportError:
    input("Странно... Библиотека os не найдена! Нажмите enter что-бы продолжить")
    OS_ACTIVE = False

try:
    print("Загружаю библиотеку: keyboard")
    import keyboard
except ImportError:
    try:
        loading_download_libary = int(input("Библиотека keyboard не найдена!\n 1.Загрузить\n 2.Отменить Загрузку (После отмены, некоторые игры не будут работать)"))
        if loading_download_libary == 1:
            os.system(f"{sys.executable} -m pip install keyboard")
        elif loading_download_libary == 2:
            sys.stdout.flush()
        else:
            print("Пожалуйста, выберите что то одно: 1 или 2")
    except ValueError:
        print("Ошибка! Выбор не может быть буквами и символами")

try:
    print("Загружаю библиотеку tkinter")
    import tkinter as tk
except ImportError:
    print("Не удалось загрузить бибилотеку tkinter")


try:
    print("Проверяю доступ к интернету...")
    print("Загружаю библиотеку: socket")
    import socket
    s = socket.create_connection(("8.8.8.8", 53), timeout=2)
    s.close()
    print("СОЕДИНЕНИЕ УСТАНОВЛЕНО!!! СЕТЕВАЯ ЖИЛА СТАБИЛЬНА!")

except OSError as e:
    while True:
        prompt_net = (
            f"Ошибка! {e}. проверте подключение к интернету, проверте кабели, роутер, Свитч (Коммутатор).\n"
            "Если после этих действий всё нормально:\n"
            "Попробуйте выключить VPN или позвоните у интернет-провайдера\n"
            "Сделайте выбор\n"
            "1. Повтор\n"
            "2. Отмена\n"
            "➔ Ваш выбор: "
        )
        raw_net = input(prompt_net).strip()
        
        # ✅ ЗАЩИТА №3: Неубиваемый фикс ввода для повтора сети
        if not raw_net.isdigit():
            print("⚠️ Пожалуйста, введите цифру 1 или 2!")
            continue
            
        internet_connection_repeat = int(raw_net)
        
        if internet_connection_repeat == 1:
            try:
                s = socket.create_connection(("8.8.8.8", 53), timeout=2)
                s.close()
                print("🌐 Повторное соединение успешно установлено!")
                break
            except OSError:
                # 👑 ТВОЙ ЛЕГЕНДАРНЫЙ ЛОГ ИНОГО МИРА ПИКСЕЛЬ-В-ПИКСЕЛЬ СЕЙВ:
                print("Ошибочка) Загрузка библиотеки socket преврана. Но в меню можно попытаться подключить сооеденение через: 9.Настройки ► 7.Войти в иной мир")                
                break
        elif internet_connection_repeat == 2:
            break
        else:
            print("⚠️ Пожалуйста, выберите пункт 1 или 2!")

except ImportError:
    while True:
        prompt_sock = (
            "Странно, библиотека socket не обнаруженна! \n"
            " 1. Повторить загрузку\n"
            " 2. Отменить Загрузку (После отмены, некоторые функции не будут работать)\n"
            "➔ Ваш выбор: "
        )
        raw_sock = input(prompt_sock).strip()
        
        # ✅ ЗАЩИТА №4: Полный сейв буфера пустого ввода
        if not raw_sock.isdigit():
            print("Пожалуйста, пишите число")
            continue
            
        loading_download_libary = int(raw_sock)
        
        if loading_download_libary == 1:
            try:
                print("Этап 1. Загрузка библиотеки socket")
                import socket
                print("УСПЕШНО\nЭтап 2. Попытка соеденении...")
                s = socket.create_connection(("8.8.8.8", 53), timeout=2)
                s.close()
                print("СОЕДЕНЕНИЕ УСТАНОСЛЕННО!!!")
                break
            except ImportError:
                print("Ошибка при загрузки!")
            except (OSError, NameError):
                print("Ошибка при соеденеии к интернету")
        elif loading_download_libary == 2:
            break
        else:
            print("Пожалуйста, пишите число")


#КНБ
rsp_wins = 0
rsp_losses = 0
rsp_combo = 0
rsp_games = 1
rsp_record_combo = 0   

#Орёл или решка
eor_wins = 0
eor_losses = 0
eor_games = 1
eor_combo = 1
eor_record_combo = 0

#Угадай число
gtn_games = 0
gtn_trying = 0

#Вордли 
wordle_games = 0
wordle_win = 0
wordle_losse = 0

#Уклонись!
rocket_score = 0
rocket_lives = 3
rocket_livesgui = "♥" * rocket_lives
rocket_combo = 0
rocket_record = 0

#Казик
casino_wallet = 100

print("Загруженно игровые переменные")

#Списки

#Системные сообщение
sysmsg = {
    # 📁 ОШИБКИ РАБОТЫ С ФАЙЛАМИ НА SSD
    "FileNotFoundError": " Ошибка! Файл не найден! Проверь путь!",
    "PermissionError":   " Ошибка! Нет прав доступа к файлу! Запусти скрипт / CMD от имени Администратора!",
    
    # ⌨️ ОШИБКИ ВВОДА ДАННЫХ И ЦИФР
    "ValueError":        " Ошибка! Выбор не может быть пустой строкой, буквами или символами фриков!",
    "IndexError":        " Ошибка! Вылет за границы массива! Такого пункта меню или ячейки нету!",
    "KeyError":          " Ошибка! В словаре нет такого ключа!",
    
    # ⚡ ОШИБКИ ЖЕЛЕЗА, КРЕМНИЯ И ЖЕСТКОЙ МАТЕМАТИКИ
    "ZeroDivisionError": " Ошибка! Деление на ноль! Защита раунда 0 сработала, статистика не обнулена!",
    # "OverflowError":     " Ошибка! Переполнение кремния! Число улетело в космос, Ryzen 7500F спасён от перегрева!",
    # "RecursionError":    " Ошибка! Стек памяти переполнен бесконечным вызовом mainmenu() в самом себе!",
    
    # 📡 ОШИБКИ СЕТИ, СОКЕТОВ И РАДМИНА
    "OSError_11001":     " Ошибка Errno 11001! Глухой обрыв сетевой жилы! Проверь кабель, свитч, роутер или VPN!",
    "TimeoutError":      " Ошибка таймаута! Время ожидания ответа сокета истекло, сеть провисла в анабиоз!",
    "ConnectionRefused": " Ошибка! Удалённый сервер мамонта в Радмине принудительно отклонил наш инжект!",
    
    # 📦 ОШИБКИ ИМПОРТА И СИНТАКСИСА КОДА
    "ImportError":       " Ошибка! Библиотека не загружена",
    "NameError":         " Ошибка! Вызвана переменная, которая ещё не была объявлена и прошита в ОЗУ!",
    "TypeError":         " Ошибка типов! Попытка сложить буквы с цифрами, зажим транзисторов аннигилирован!",
    
}


#Да/Нет
yes = ["y", "yes", "д", "да", "ага", "конечно",]
no = ["n", "no", "н", "нет", "неа", "не",]

print("Загруженно системные списки")

# ANSI ЦВЕТА
# Обычные цвета (30-37)
BLACK = '\033[30m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
WHITE = '\033[37m'
CLEAR = '\033[0m'

# Яркие цвета (90-97)
BRIGHT_BLACK = '\033[90m'
BRIGHT_RED = '\033[91m'
BRIGHT_GREEN = '\033[92m'
BRIGHT_YELLOW = '\033[93m'
BRIGHT_BLUE = '\033[94m'
BRIGHT_MAGENTA = '\033[95m'
BRIGHT_CYAN = '\033[96m'
BRIGHT_WHITE = '\033[97m'

clients_poll = []
pool_lock = threading.Lock()
global_max_player = 2

# game_window = tk.Tk()
# game_window.title("ALL PYTHON GAMES IN ONE FILE")
# game_window.geometry("280x180")
# game_window.config(background="black")
# tk.Label(game_window,text="Ожидаем загрузку игры!", fg="red", bg="black").pack(expand=True)


print("Загруженно системные переменные")

def color_print(text, bgcolor, textcolor):
    """
    bgcolor:   '1' - Синий фон (для хедера БИОСа), '7' - Светло-серый фон (для базы color 71)
    textcolor: 'F' - Ярко-белый текст, '1' - Строгий синий текст
    """
    # Снайперская карта соответствия твоих HEX-регистров под низкоуровневые ANSI-коды ОЗУ
    ansi_bg = {
        "1": "\033[44m",  # Синий фон шапки БИОСа
        "7": "\033[47m"   # Светло-серый фон (база под твой color 71)
    }
    ansi_fg = {
        "f": "\033[37;1m", "F": "\033[37;1m", # Ярко-белые буквы хедера
        "1": "\033[34m"                        # Строгий синий текст каноничного color 71
    }
    
    # Если пресет не совпал — оставляем дефолтный серый фон и синий текст
    bg = ansi_bg.get(bgcolor, "\033[47m")
    fg = ansi_fg.get(textcolor, "\033[34m")
    reset = "\033[0m"
    
    # Склеиваем байты: Фон + Цвет текста + Текст + Сброс и перевод строки!
    sys.stdout.write(bg + fg + str(text) + reset + "\n")
    sys.stdout.flush()

def exitgame():
        print("----===ТИТРЫ===----")
        print("| Автор-Программист|")
        print("|LYOLIK            |")
        print("|                  |")
        print("|Тестер            |")
        print("|nevtuch           |")
        print("|                  |")
        print("|Журналисты (<18)  |")
        print("|Гриб              |")
        print("|Фиолетовая        |")
        print("|Камма             |")
        print("|Санёк             |")
        print("|Турок (ФИНИКИ)    |")
        print("|                  |")
        print("|ЛИЦЕНЗИЯ FREEWARE |")
        print("|А нафига я это д- |")
        print("|обавил??????????? |")
        print("|ВНИМАНИЕ          |")
        print("|Есть куски вайбко-|")
        print("|динга!!!!!!!!!!!!!|")
        print("====================")
        print("\nСпасибо за игру!☻☻☻\n")
        print("☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻")
        print("☻Огромное спасибо!☻")
        print("☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻☻")

print("Программа загруженна!")

def rsp():
    print("=== Добро пожаловать в 'камень, ножницы и бумага' ===")
    global rsp_combo, rsp_wins, rsp_games, rsp_losses, rsp_record_combo, rsp_win_rate, rsp_losse_rate,sysmsg

    while True:
        print(f"\n=== РАУНД {rsp_games} ===")
        print(f"Поражений: {rsp_losses} Выигрышей: {rsp_wins}")
        
        bot_choise = random.randint(1, 3)
        
        try:
            if deve == "False":  # developer_only
                choise = int(input("Что вы выбираете? \n1.Камень\n2.Ножницы\n3.Бумага\n4.Выход\n").strip())
            else:
                choise = int(input(f"Что вы выбираете? {bot_choise}\n1.Камень\n2.Ножницы\n3.Бумага\n4.Выход\n").strip())
        except ValueError:
            print(sysmsg["ValueErrorMSG"])   
            continue  # Возврат к началу цикла для повторного ввода

        if choise == 4:
            # Предотвращение деления на ноль, если выход совершен в первом раунде
            total_games = rsp_games if rsp_games > 0 else 1
            rsp_win_rate = (rsp_wins / total_games) * 100
            rsp_losse_rate = (rsp_losses / total_games) * 100

            print(f"=== СТАТИСТИКА ===\n Процент побед: {rsp_win_rate:.1f}% Процент поражений: {rsp_losse_rate:.1f}% \nЛучшее комбо: {rsp_record_combo} ")
            
            with open('rsp_stats.txt', 'w', encoding='utf-8') as rsp_stat:
                rsp_stat.write(f'Комбо {rsp_combo}, {rsp_record_combo}| Выигрыш/проигрыш: {rsp_wins}/{rsp_win_rate:.1f}%| {rsp_losses}/{rsp_losse_rate:.1f}% ')
                print("Ваша статистика записана в файле 'rsp_stats.txt'")
            
            input("Нажмите enter, чтобы закрыть игру...")
            mainmenu()
            break

        elif choise not in [1, 2, 3]:
            print("Некорректный выбор. Пожалуйста, выберите пункт от 1 до 4.")
            continue

        # Определение победителя
        if (choise == 1 and bot_choise == 2) or (choise == 2 and bot_choise == 3) or (choise == 3 and bot_choise == 1):
            rsp_combo += 1
            print(f"Вы выиграли!\nКомбо: {rsp_combo}")
            rsp_games += 1
            rsp_wins += 1
            
            # Корректное обновление рекорда комбо
            if rsp_combo > rsp_record_combo:
                rsp_record_combo = rsp_combo
                
        elif choise == bot_choise:
            print(f"Ничья! Бот также выбрал {bot_choise}.")
            # При ничьей комбо обычно сохраняется, но раунд можно не засчитывать как поражение
            
        else:
            rsp_combo = 0
            print(f"Вы проиграли! Бот выбрал {bot_choise}.")
            rsp_games += 1
            rsp_losses += 1

def eor():
    print(f"=== Добро пожаловать в 'Орёл или решка?' {name}! \n")
    
    global eor_combo, eor_wins, eor_games, eor_losses, eor_record_combo, eor_win_rate, eor_losse_rate, eor_win_rate
    

    while True:

        print(f"=== РАУНД {eor_games} ===\n Победа: {eor_wins} \n Поражение: {eor_losses}")
        print("\n1. Орёл \n2. Решка \n3. Выход!")
        money = random.randint(1,2)

        try:
            if deve == "False": #developer_only
                eor_choise = int(input(f"{name}, Орёл или решка?").strip())
            else:
                eor_choise = int(input(f"{name}, Орёл или решка? {money}").strip())
        except ValueError:
            print(sysmsg["ValueErrorMSG"])
        if eor_choise == 1 or eor_choise == 2:
            if money == eor_choise:
                print(f"{name}, ВЫ ВЫЙГРАЛИ!")
                eor_wins += 1
                eor_combo += 1
                eor_games += 1
                if eor_combo >= 2:
                    print(f"Комбо! {eor_combo}")
                if eor_combo >= eor_record_combo:
                    eor_record_combo = eor_combo
            else:
                print("Вы проиграли!")
                eor_losses += 1
                eor_combo = 0
                eor_games += 1
        
        elif eor_choise == 3:
            print(f"До свидания, {name}!")
            eor_win_rate = (eor_wins / eor_games) * 100
            eor_losse_rate = (eor_losses / eor_games) * 100
            
            print(f"\n === СТАТИСТИКА ===\nПроцент побед: {eor_win_rate:.1f}%\nВсего игр: {eor_games} \nПроцент поражении: {eor_losse_rate:.1f}%\nКомбо!: {eor_combo}\nЛучшее комбо: {eor_record_combo}\n")
            input("Нажмите enter, что-бы закрыть игру...")
            mainmenu()
            break
        
        elif eor_choise == ValueError:
            print (f"{name}, Пишите либо 1(Орёл) 2(Решка) 3(Выход)!")
        else:
            print (f"{name}, Пишите либо 1(Орёл) 2(Решка) 3(Выход)!")

def print_board(fields):
    """Вывод игрового поля"""
    print("\n--- ПОЛЕ ---")
    print(f"1. {fields[0]}  2. {fields[1]}  3. {fields[2]}")
    print(f"4. {fields[3]}  5. {fields[4]}  6. {fields[5]}")
    print(f"7. {fields[6]}  8. {fields[7]}  9. {fields[8]}\n")

def check_winner(fields, player):
    """Проверка победы игрока"""
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # строки
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # столбцы
        [0, 4, 8], [2, 4, 6]  # диагонали
    ]
    
    for combo in winning_combinations:
        if fields[combo[0]] == fields[combo[1]] == fields[combo[2]] == player:
            return True
    return False

def is_board_full(fields):
    """Проверка заполненности поля"""
    return "▢" not in fields

def kn():
    kn_yes = {'y', 'yes', 'д', 'да'}
    kn_no = {'n', 'no', 'н', 'нет'}

    print(f"=== Привет, {name}. Вы играете в 'Крестики‑нолики' ===")
    
    while True:
        kn_ktr = input("Вы знаете правила этой игры? ").strip().lower()

        if kn_ktr in kn_yes:
            print("Начинаем игру!\n")
            break
        elif kn_ktr in kn_no:
            print("\nПравила:\n"
                  "1. Играют два игрока: X и O.\n"
                  "2. Игроки по очереди ставят свои знаки в пустые клетки.\n"
                  "3. Побеждает тот, кто первым выстроит 3 своих знака:\n"
                  "   - по горизонтали, вертикали или диагонали.\n"
                  "4. Если все клетки заняты, а победителя нет — ничья.\n")
            you_ready = input("Прочитали? (Просто напишите да)")
            if you_ready in kn_yes:
                break
            elif you_ready in kn_no:
                print("\nПравила:\n"
                  "1. Играют два игрока: X и O.\n"
                  "2. Игроки по очереди ставят свои знаки в пустые клетки.\n"
                  "3. Побеждает тот, кто первым выстроит 3 своих знака:\n"
                  "   - по горизонтали, вертикали или диагонали.\n"
                  "4. Если все клетки заняты, а победителя нет — ничья.\n")
            else:
                print("Пожалуйста, введите 'y/n', 'yes/no' или 'да/нет'.")

        else:
            print("Пожалуйста, введите 'y/n', 'yes/no' или 'да/нет'.")

    # Инициализация поля (▢ = пустая клетка)
    fields = ["▢"] * 9
    current_player = "X"

    while True:
        print_board(fields)

        try:
            move = int(input(f"Игрок {current_player}, введите номер клетки (1–9): ")) - 1

            # Проверка корректности ввода
            if move < 0 or move > 8:
                print("Ошибка: введите число от 1 до 9.")
                continue

            if fields[move] != "▢":
                print("Клетка уже занята! Выберите другую.")
                continue

        except ValueError:
            print("Ошибка: введите число!")
            continue

        # Обновление поля
        fields[move] = current_player

        # Проверка победы
        if check_winner(fields, current_player):
            print_board(fields)
            print(f"!🎉 Игрок {current_player} победил!")
            break

        # Проверка ничьи
        if is_board_full(fields):
            print_board(fields)
            print("🤝 Ничья!")
            break

        # Смена игрока
        current_player = "O" if current_player == "X" else "X"

    # Предложение сыграть ещё
    play_again = input("Хотите сыграть ещё раз? (y/n): ").strip().lower()
    if play_again in {'y', 'yes', 'д', 'да'}:
        kn()  # Рекурсивный вызов для новой игры
    else:
        print(f"Спасибо за игру, {name}! До свидания!")
        input("Нажмите на Enter, что-бы продолжить...")
        mainmenu()


def gtn():
    global gtn_games, gtn_trying
    # Списки допустимых ответов 
    gtn_yes = {'y', 'yes', 'д', 'да'}
    gtn_no = {'n', 'no', 'н', 'нет'}
 
    print(f"=== Привет, {name}! Добро пожаловать в 'Угадай число!' ===")
    input("Нажмите Enter, чтобы продолжить...")
    
    while True:    
        while True:
            try:
                dif = int(input("Выберите число (можно до 999 999 999 999): ").strip())
                if dif > 999999999999:
                    print("Ошибка: слишком большое число!")
                elif dif < 1:
                    print("Ошибка: число отрицательное!")
                else:
                    number_bot = random.randint(1, dif)
                    break
            except ValueError:
                print(sysmsg["ValueErrorMSG"]) #"Ошибка: введено неверное значение!"
        
        # Основная часть игры
        while True:
            try:
                # Учитываем попытку сразу
                gtn_trying += 1
                
                if deve == "True":
                    guessing = int(input(f">>> {number_bot} "))
                else:
                    guessing = int(input("Введите число... "))
                
                if guessing > dif:
                    print("Ошибка: введено число больше допустимого диапазона!")
                elif guessing > number_bot:
                    print("<" if deve == "True" else "Меньше!")
                elif guessing < number_bot:
                    print(">" if deve == "True" else "Больше!")
                else:
                    print("Вы угадали число!")
                    gtn_games += 1
                    break
                    
            except ValueError:
                print("Ошибка: введено неверное значение!")
                gtn_trying -= 1  # Не засчитываем ошибочный ввод как попытку
        
        # Запрос на повторную игру
        while True:
            pa_req = input(f"{name}, вы готовы играть ещё раз? (Y/N): ").strip().lower()
            if pa_req in gtn_yes:
                print("Начинаем новую игру!\n")
                break
            elif pa_req in gtn_no:
                print("Пока!\n")
                print(f"=== СТАТИСТИКА ===\n-- Всего игр: {gtn_games} | Всего попыток: {gtn_trying} --")
                input("Нажмите Enter, чтобы продолжить... ")
                return
            else:
                print("Ошибка: ответ не из списка. Введите Y/N или Да/Нет.")

def wordle():
    global wordle_games, wordle_win, wordle_losse, yes, no, name
    wordle_engwords = ["HELLO", "WORLD", "CRANE", "BREAD", "GIVER", "GREAT", "NEVER"]
    wordle_ruswords = [
        "АПЕЛЬ", "БАГОР", "БЕРЕГ", "ВЕСНА", "ВОРОН",
        "ГАРАЖ", "ГОРОД", "ДОСКА", "ДРУГА", "ЕЗДАЛ",
        "ЖУКИТ", "ЗАБОР", "ЗВЕНО", "ИГРАЛ", "КАНАТ",
        "КОШКА", "ЛЕСОК", "МАЙКА", "МОРЕХ", "НОМЕР",
        "ОСТРО", "ПАРОМ", "ПТИЦА", "РАДАР", "РОМАН",
        "САРАЙ", "СЕТКА", "СОСНА", "ТАНЕЦ", "ТРАВА",
        "УЛИЦА", "ФИАЛК", "ХЛЕБЬ", "ЦАРЬК", "ЧАШКА",
        "ШКОЛА", "ЩУКАТ", "ЭХОЛА", "ЭПОХА" "ЮННАТ", "ЯГОДА"
    ]
    
    # Выбор количества попыток
    if deve == "True":
        wordle_attemps = int(input(">>> Введите количество попыток: "))
    else:
        wordle_attemps = 6

    print(f"=== Добро пожаловать в 'Вордли', {name}! ===")
    
    
        
    while True: # Выбор языка
        try:
            wordle_lang_words = int(input("1. Английский\n2. Русский\nС какими словами будете играть? "))
            
            if wordle_lang_words == 1:  # Английский
                wordle_word = random.choice(wordle_engwords)
                wordle_alphabet = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                wordle_dictionary = wordle_engwords
                if deve == "True":
                    print(f"Выбрано: {wordle_word}")
                    wordle_games += 1
                else:
                    print("Начинаем угадывание!")
                    wordle_games += 1
                break
            elif wordle_lang_words == 2:  # Русский
                wordle_word = random.choice(wordle_ruswords)
                wordle_alphabet = set('АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ')
                wordle_dictionary = wordle_ruswords
                if deve == "True":
                    print(f"Выбрано: {wordle_word}")
                    wordle_games += 1
                else:
                    print("Начинаем угадывание!")
                    wordle_games += 1
                break
            else:
                print("Ошибка: выберите 1 или 2.")
        except ValueError:
            print("Ошибка: введено неверное значение (ожидается число).")


    # Игровой цикл
    for attempt in range(1, wordle_attemps + 1):
        guess = input(f"Попытка {attempt}/{wordle_attemps}. Введите слово: ").strip().upper()

        # Валидация ввода
        if len(guess) != 5:
            print("Ошибка: слово должно содержать ровно 5 букв.")
            continue

        # Проверка алфавита (в зависимости от выбранного языка)
        if wordle_lang_words == 1:  # Английский
            if not all('A' <= char <= 'Z' for char in guess):
                print("Ошибка: используйте только английские буквы (A‑Z).")
                continue
        else:  # Русский
            if not all('А' <= char <= 'Я' for char in guess):
                print("Ошибка: используйте только русские буквы (А‑Я).")
                continue

        if guess not in wordle_dictionary:
            print("Ошибка: такого слова нет в словаре игры. Попробуйте другое.")
            continue

        # Формирование результата
        result = []
        for i, letter in enumerate(guess):
            if letter == wordle_word[i]:
                result.append("З " + letter)  # Зелёная метка (на своём месте)
            elif letter in wordle_word:
                result.append("Ж " + letter)  # Жёлтая метка (есть в слове)
            else:
                result.append("С " + letter)  # Серая метка (нет в слове)

        print("Результат: " + " ".join(result))

        # Проверка победы
        if guess == wordle_word:
            print(f"\n Поздравляем! Вы угадали слово «{wordle_word}» за {attempt} попыток.")
            wordle_win += 1
            while True:
                wordle_again = input("Хотите ещё сыграть партию?")
                if wordle_again in yes:
                    wordle()
                elif wordle_again in no:
                    print(f"Пока, {name}")

    # Поражение
    print(f"\n Игра окончена. Загаданное слово: «{wordle_word}».")
    wordle_losse += 1

def rocket():
    global rocket_lives, rocket_score, rocket_combo, rocket_livesgui, name, rocket_record
    rocket_direction = ["l", "c", "r"]
    rocket_words = ["не расстраивайся, но у тебя", "у тебя такой был шанс! Но ты добился", "ты старался! У тебя"]
    rocket_wordsrand = random.choice(rocket_words)
    print("=== Добро пожаловать в 'Уклонись!' ===")
    input("Нажмите Enter чтобы пордолжить...")
    while True:
        rocket_random = random.choice(rocket_direction)
        print(f"Очки: {rocket_score} | Жизни: {rocket_livesgui}")
        if deve == "True":
            rocket_choicedir = input(f"Выберите направление: ←(l) ⨀(c) →(r) {rocket_random}, {rocket_lives} (Если вы хотите выйти, {name}, Напишите 0)")
        else:
            rocket_choicedir = input(f"Выберите направление: ←(l) ⨀(c) →(r) (Если вы хотите выйти, {name}, Напишите 0)")

        if rocket_choicedir == rocket_random:
            print("Столкновение!")
            rocket_lives -= 1
            rocket_livesgui = "♡" * rocket_lives
            if rocket_lives == 0:
                print("Проигрыш!")
                print(f"{name}, {rocket_wordsrand}: Очки: {rocket_score} | Лучшее комбо: {rocket_record}")
                input("Нажмите Enter чтобы пордолжить...")
                mainmenu()
        elif rocket_choicedir == "0":
            print(f"{name}, {rocket_wordsrand}: Очки: {rocket_score} | Лучшее комбо: {rocket_record}")
            input("Нажмите Enter чтобы пордолжить...")
            mainmenu()
            break
        elif rocket_choicedir not in rocket_direction:
            print("Нету такого направление... ПРОПУСК ХОДА")
            rocket_combo = 0
            rocket_livesgui = "♥" * rocket_lives
        elif not rocket_choicedir == rocket_random:
            print("Уклонился")
            rocket_score += 1
            rocket_combo += 1
            rocket_livesgui = "♥" * rocket_lives
            if rocket_combo > rocket_record:
                rocket_record = rocket_combo
            if rocket_combo >= 5:
                rocket_lives += 1
                rocket_score += 5
                rocket_livesgui = "★" * rocket_lives
                if rocket_combo > rocket_record:
                    rocket_record = rocket_combo
            elif rocket_combo >= 10:
                rocket_lives += 5
                rocket_score += 10
                rocket_livesgui = "✪" * rocket_lives
                if rocket_combo > rocket_record:
                    rocket_record = rocket_combo
            elif rocket_combo >= 25:
                rocket_lives += 10
                rocket_score *= 2
                rocket_livesgui = "✪✪✪" * rocket_lives
                if rocket_combo > rocket_record:
                    rocket_record = rocket_combo
    
def casino():
    global casino_wallet
    try:
        with open("money.wallet", "r") as casino_open_wallet:
            content = casino_open_wallet.read().strip()
            if content:
                casino_wallet = float(content)  
            else:
                casino_wallet = 100
    except FileNotFoundError:
        casino_wallet = 100
        with open("money.wallet", "w") as casino_save_wallet:
            casino_save_wallet.write(str(casino_wallet))  
    casino_yes = ["y", "yes", "д", "да", "ага", "конечно",]
    casino_no = ["n", "no", "н", "нет", "неа", "не",]
    symbols = ["1", "3", "5", "7"]
    print("=== КАЗИНО-СЛОТЫ ===")
    while True:
        if not WINSOUND_ACTIVE == False:
            casino_want_sounds = input("Вы хотите, что-бы игра ИЗДАВАЛА звуковые эффекты?")
            if casino_want_sounds in casino_yes:
                casino_sounds = 1
                winsound.MessageBeep()
                winsound.Beep(750,500)
                winsound.Beep(750,500)
                winsound.Beep(750,200)
                winsound.Beep(500,200)
                winsound.Beep(450,500)
                break
            elif casino_want_sounds in casino_no:
                casino_sounds = 0
                break
            else:
                if casino_sounds == 1:
                    winsound.Beep(1000, 200)
                    winsound.Beep(1000, 200)
                    winsound.Beep(1000, 200)
                print("Ошибка!")
        else:
            casino_sounds = 0
    while True:
        while True:
            try:
                print(f"\n=== БАЛАНС {casino_wallet}$ ===")
                casino_bet = int(input("Введите сумму ставки (0 если не хотите....)").strip())
                if casino_bet < 1:
                    mainmenu()
                    break
                elif casino_bet > casino_wallet:
                    if casino_sounds == 1:
                        winsound.Beep(1000, 200)
                        winsound.Beep(1000, 200)
                        winsound.Beep(1000, 200)
                    print(f"У вас {casino_wallet}$!")
                else:
                    break
            except ValueError:
                if casino_sounds == 1:
                    winsound.Beep(1000, 200)
                    winsound.Beep(1000, 200)
                    winsound.Beep(1000, 200)
                print("Ошибка! Сумма для депа не может быть символы.")
        if  not casino_bet >= casino_wallet / 2: 
            slot1 = random.choice(symbols)
            slot2 = random.choice(symbols)
            slot3 = random.choice(symbols)
        else:
            slot1, slot2, slot3 = random.sample(symbols, 3)
            slot1 = random.choice(symbols)
            slot2 = random.choice(symbols)
            if slot2 == slot1:
                slot2 = random.choice(symbols)
            slot3 = random.choice(symbols)
            if slot3 == slot2 or slot1:
                slot3 = random.choice(symbols)
        print("Крутим!")
        for i in range(5):
            if casino_sounds == 1:
                winsound.Beep(600 + i*100, 100)
        print(slot1 + slot2 + slot3)
        if slot1 == slot2 or  slot3 == slot2 or slot1 == slot3:
            casino_wallet += casino_bet * 3
            print(f"=-{slot1}|{slot2}|{slot3}-=")
            print("=== 3x! ===")
        elif slot1 == slot2 == slot3:
            print(f"==--{slot1}|{slot2}|{slot3}--==")
            casino_wallet *= 10
            if casino_sounds == 1:
                winsound.Beep(1000, 200)
                winsound.Beep(1000, 200)
                winsound.Beep(1000, 200)
            print("===-- 10x !ДЖЕКПОТ! x10 --===")

        else:
            print(f"=-{slot1}|{slot2}|{slot3}-=")
            print(f"О нет! Вы поиграли!")
            casino_wallet -= casino_bet
            if casino_sounds == 1:
                winsound.Beep(750, 1000)
                winsound.Beep(500, 1000)
        
        casino_want_2play = input("Вы готовы играть?")
        if casino_want_2play in casino_yes and casino_wallet <= 1:
            print("О нет! У вас нету больше денег!")
            print("Зачисляем...")
            casino_wallet = random.randint(50, 150)
            print("Зачислили вам денга")

        elif casino_want_2play in casino_no:
            with open("money.wallet", "w") as casino_wallet_close:
                casino_wallet_close.write(str(casino_wallet))  
                print(f"Файл записан! Баланс: {casino_wallet}$") 
            input("Нажмите на Enter, что-бы продолжить")
            if casino_sounds == 1:
                winsound.Beep(750, 1000)
                winsound.Beep(500, 1000)
            mainmenu()
            break

def check_internet():
    try:
        print("Проверяю доступ к интернету...")
        s = socket.create_connection(("8.8.8.8", 53), timeout=2)
        s.close()
        print("🌐 СОЕДИНЕНИЕ УСТАНОВЛЕНО!!! СЕТЕВАЯ ЖИЛА СТАБИЛЬНА!")

    except OSError as e:
        while True:
            prompt_net = (
                f"Ошибка! {e}. проверте подключение к интернету, проверте кабели, роутер, Свитч (Коммутатор).\n"
                "Если после этих действий всё нормально:\n"
                "Попробуйте выключить VPN или позвоните у интернет-провайдера\n"
                "Сделайте выбор\n"
                "1. Повтор\n"
                "2. Отмена\n"
                "➔ Ваш выбор: "
            )
            raw_net = input(prompt_net).strip()
            
            # ✅ ЗАЩИТА №3: Неубиваемый фикс ввода для повтора сети
            if not raw_net.isdigit():
                print("⚠️ Пожалуйста, введите цифру 1 или 2!")
                continue
                
            internet_connection_repeat = int(raw_net)
            
            if internet_connection_repeat == 1:
                try:
                    s = socket.create_connection(("8.8.8.8", 53), timeout=2)
                    s.close()
                    print("🌐 Повторное соединение успешно установлено!")
                    break
                except OSError as e:
                    # 👑 ТВОЙ ЛЕГЕНДАРНЫЙ ЛОГ ИНОГО МИРА ПИКСЕЛЬ-В-ПИКСЕЛЬ СЕЙВ:
                    print(f"Ошибка сети: {e}.  Повторите попытку через настройки")             
                    break
            elif internet_connection_repeat == 2:
                break
            else:
                print("⚠️ Пожалуйста, выберите пункт 1 или 2!")

def open_lobby():
    global global_max_player
    # 👑 ИСПРАВЛЕНО: Ювелирное выравнивание системных отступов Артёма под 120 FPS!
    os.system("mode con: cols=100 lines=26")
    print("\033[H\033[J", end="") # Стираем старые кадры ОЗУ без мерцания
    
    color_print("В иной мир...", 7, 2)
    
    # 👑 СИНЯЯ ПОЛОСА БИОСА В КОНЦЕ МЕНЮ С ТЕГОМ СИНДИКАТА!
    color_print("\nВыберите:\n1. Создать комнату\n2. Пойти в гости", "7", "1")
    color_print(" Выбор лобби // Branded by: -P.S. Blico. " + " " * 56, "1", "F")
    lobby_choise_settings = input("➔ ").strip()

    # --------------------------------------------------------------------------------
    # 🛰️ ВЕТКА №1: СОЗДАТЬ КОМНАТУ (ХОСТ-СЕРВЕР АРТЁМА)
    # --------------------------------------------------------------------------------
    if lobby_choise_settings == "1":
        lobby_settings = input("\nНастройка лобби:\n1. Максимальное количество игроков\n0. Выход\n➔ ").strip() 
        
        if lobby_settings == "1":
            raw_max = input("Введите макс. количество игроков в лобби: (от 2 до 16) ➔ ").strip()
            if raw_max.isdigit():
                global_max_player = int(raw_max)
            print(f"Теперь лобби может вместить {global_max_player} человек")
        elif lobby_settings == "0":
            print("Выход из настроек..."); return

        random_lobby_port = random.randint(49152, 65535)

        raw_port = input(f"пока функция мультиплеера в бета тесте, у нас есть сгенерирован порт {random_lobby_port}.\n Что это такое?\n     Я сейчас тестирую функцию мультиплеера, и решил добавить генератор портов\n\n Что такое порты?\n 'Порты', это пинкод к комнате, при котором, при с сходством портов, создатель лобби принимает к собой. (если впустит) \n\n А зачем это всё нужно?\n    Как зачем? Не помирать от скуки!\n\n Что делать, если интернета вообще нету? \n     Если у вас компьютеры соедены в локальную сеть (LAN) через коммутатора или банальным роутером, то у вас есть шансы поиграть)))\nНажмите Enter, что-бы принять сгенерированый порт-ключ ➔ ").strip()

        lobby_port = int(raw_port) if raw_port.isdigit() else random_lobby_port

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Хак: предотвращает залипание порта в ОЗУ
        
        try:
            s.bind(("0.0.0.0", lobby_port))
            print(f"\nСлушаем порты сетей... Ожидаем коннект друга на порт-ключ: [ {lobby_port} ]")
            
            # Передаем динамический лимит игроков операционке винды вместо жесткой единицы!
            s.listen(global_max_player)
            
            conn, addr = s.accept()
            print(f"🟢 [💥 TARGET ONLINE]: В лобби зашёл: {addr}")

            # 👑 ФИКС: Кодируем приветственный пакет строго в UTF-8 для синхронизации потока!
            conn.sendall("MULTIPLAER\n".encode('utf-8'))

            while True:
                print("\n====================================================")
                print(f"👑 ЛИДЕР ЛОББИ АРТЁМ | МАКС СЛОТОВ: [{global_max_player}] | ПОРТ: {lobby_port}")
                print("====================================================")
                admin_choise = input("[Лидер лобби] Ваши действия: \n1. Отправить сообщение\n2. Выбрать игру\n3. Настройки лобби\n4. Список игроков\n5. Выгнать\n6. Закрыть лобби\n➔ ").strip()
                
                if admin_choise == "1":
                    msg_text = input("Отправьте сообщение: ").strip()
                    if msg_text:
                        conn.sendall(f"MSG:{msg_text}\n".encode('utf-8'))
                        print(f"Сообщение '{msg_text}' отправлено в сокет!")
                        
                elif admin_choise == "2":
                    print("\n--- Добро пожаловать на 'ALL PYTHON GAMES IN ONE FILE' MULTIPLAYER EDITION ---")
                    print("1. Камень-ножницы-бумага")
                    print("0. Выход")
                    
                    admin_choise_game = input("\nВыберите игру... ➔ ").strip()
                    
                    if admin_choise_game == "1":
                        conn.sendall("Выбрана игра: Камень-Ножницы-Бумага\n".encode('utf-8'))
                        conn.sendall("GAME_RSP\n".encode('utf-8'))
                        print("\n🚀 Запуск пакетного боя Камень-Ножницы-Бумага на 120 FPS..."); break
                        
                elif admin_choise == "6":
                    conn.sendall("LOBBY_CLOSED\n".encode('utf-8'))
                    print("🔌 Принудительно закрываем лобби по приказу Лидера."); break
        except Exception as e:
            print(f"❌ Ошибка сетевого ядра хоста: {e}")
        finally:
            print("nakanech - Лог очистки сокетов сработал.")
            s.close()

    # --------------------------------------------------------------------------------
    # 💻 ИСПРАВЛЕННАЯ ВЕТКА №2: КЛИЕНТ (ПОЙТИ В ГОСТИ К АРТЁМУ)
    # --------------------------------------------------------------------------------
    elif lobby_choise_settings == "2":
        print("\n====================================================")
        print("💻 ПОДКЛЮЧЕНИЕ К ДИНАМИЧЕСКОМУ ЛОББИ АРТЁМА")
        print("====================================================")
        
        server_ip = input("📡 Введи IP-адрес Артёма из Radmin VPN (Enter для теста) ➔ ").strip()
        if not server_ip: server_ip = "127.0.0.1"
        
        raw_port = input("🎛️ Введи уникальный ПОРТ лобби Артёма ➔ ").strip()
        lobby_port = int(raw_port) if raw_port.isdigit() else random_lobby_port
        
        try:
            print(f"\n🔄 Пробиваем сокет-канал до {server_ip}:{lobby_port}...")
            s = socket.create_connection((server_ip, lobby_port), timeout=10)
            print("🟢 Успешный коннект к Артёму! Вы вошли в лобби.")
            
            # 👑 ГЛАВНЫЙ СТЕНД УДЕРЖАНИЯ СЕТИ: Весь цикл строго ЗАЖАТ внутри try!
            while True:
                # Фиксируем декодирование строго через безопасный игнор ошибок ASCII-хвостов
                server_packet = s.recv(1024).decode('utf-8', errors='ignore').strip()
                
                if not server_packet:
                    print("🔌 Соединение закрыто сервером."); break
                    
                if "MULTIPLAER" in server_packet:
                    print("📡 [СТАТУС]: Вы успешно авторизованы в мультиплеере Артёма!")
                elif "MSG:" in server_packet:
                    # Ищем маркер сообщения в потоке пакета
                    for line in server_packet.split('\n'):
                        if line.startswith("MSG:"):
                            print(f"💬 [СООБЩЕНИЕ ОТ АРТЁМА]: {line[4:]}")
                elif "GAME_RSP" in server_packet:
                    print("🚀 МАРШАЛ АРТЁМ ЗАПУСТИЛ ИГРУ: Камень-Ножницы-Бумага! Начинаем раунд!")
                    break
                elif "LOBBY_CLOSED" in server_packet:
                    print("🔌 Лидер принудительно закрыл это лобби."); break
            
            s.close()
            print("🔌 Сессия удержания ОЗУ успешно завершена.")
            
        except OSError as e:
            print(f"❌ ОШИБКА СВЯЗИ! Не удалось найти лобби. [ Errno {e.errno} ]")
            print("💡 Подсказка: Провеpь порт, выключи VPN или проверь статус Хоста!")



def mainmenu():
        #Системные перемменые (!НЕ ТРОГАТЬ!!!!!Не путать iq с интелектом!)
        global name, iq
        #Игры
        global rsp_combo, rsp_wins, rsp_games, rsp_losses, rsp_record_combo, rsp_win_rate, rsp_losse_rate, rsp_win_rate #К-Н-Б
        global eor_wins, eor_losses, eor_record_combo, eor_combo, eor_games #ОИР
        global gtn_games, gtn_trying #УЧ
        global wordle_games, wordle_losse, wordle_wins #Вордли
        global rocket_lives, rocket_combo, rocket_live, rocket_record, rocket_score #Уклонись!
        global casino_wallet #Казик

        yes = ["y", "yes", "д", "да", "ага", "конечно",]
        no = ["n", "no", "н", "нет", "неа", "не",]
        days_ru = ("Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс")
        day_str = days_ru[time.localtime().tm_wday]
        while True:
            try:
                print("--- Добро пожаловать на 'ALL PYTHON GAMES IN ONE FILE' ---")
                print(time.strftime(f"|Сегодня: %d.%m.%Y | Время: %H:%M | День недели {day_str}|", time.localtime()))
                print("-Главное меню-")
                print("1. Камень-ножницы-бумага")
                print("2. Орёл или решка?")
                print("3. Крестики-нолики")
                print("4. Угадай число!")
                print("5. Вордли")
                print("6. Уклонись!")
                print("7. Казик")
                print("8. Дальше")
                print("9. Настройки")
                print("0. Выход")
        
        
                menu_choice = int(input("Введите цифру из этого списка: ").strip())
                
                if menu_choice == 0:
                    exitgame()
                    sys.exit(0)
                    break
                    
                elif menu_choice == 1:
                    print("Выбрана игра: 'Камень-ножницы-бумага'")
                
                    rsp()
                    break
                elif menu_choice == 2:
                    print("Выбрана игра: 'Орёл или решка?'")
                    eor()
                    break
                elif menu_choice == 3:
                    print("Выбрана игра: 'Крестики нолики'")
                    kn()
                    break
                elif menu_choice == 4:
                    print("Выбранна игра: 'Угадай число!'")
                    gtn()
                    break
                elif menu_choice == 5:
                    print("Выбранна игра: 'Ворди'")
                    wordle()
                    break
                elif menu_choice == 6:
                    print("Выбранна игра: Уклонись!")
                    rocket()
                    break
                elif menu_choice == 7:
                    print("Выбранна игра: Казик!")
                    casino()
                    break
                elif menu_choice == 8:
                    print("---==Страница: 2==---")

                    while True:
                        try:
                            print("Пока-что ничего нет!")
                            if deve == "True":
                                print("1. Test8.py")
                                print("2. N tkTEST8.py")
                            print("0. выход")
                            menu_choice = int(input("Введите цифру из этого списка: "))
                            if menu_choice == 0:
                                if deve == "True":
                                    print("Выхожу...")
                                    input("Нажмите Enter, что-бы продолжить:")
                                break
                            elif menu_choice == 1 and deve == "True":
                                import test8
                                test8.pbte()
                            else:
                                print("Нету такого опции!")
                        except ValueError:
                            print("Ошибка!: Пожалуйста, введите число или цифру")

                elif menu_choice == 9:
                    print("--- Настройки ---")
                    

                    while True:
                        try:
                            print("1. Сменить имя")
                            # print("2. Включить режим разработчика")
                            print("2. Статистика")
                            print("3. Помощь")
                            print("4. Ручное сохранение имени")
                            print("5. Ручная загрузка имени")
                            print("6. Поменять цвет логов (строк)")
                            print("7. В иной мир...")
                            print("8. Проверить подключение к интернету")
                            print("0. Выход")
                            menu_settings_choice = int(input("Введите цифру из этого списка: ").strip())

                            if menu_settings_choice == 1:
                                name_new = input("Введите новое имя (Если не хотите, просто нажмите enter)")
                                if len(name_new) >= 0:
                                    name = name_new
                                    print(f"Новое имя: {name}")
                                    input("Нажмите на enter, что-бы продолжить...")
                                elif len(name_new) == 0:
                                    print("Ничего не изменилось!")
                            elif menu_settings_choice == 2:
                                gamestats = []
                                print("=== СТАТИСТИКА ВСЕХ ИГР ===")
    
                                if rsp_games > 1:
                                    gamestats.append(f"=== Камень-ножницы-бумага ===")
                                    gamestats.append(f"{rsp_wins} Побед : {rsp_losses} Поражений = {rsp_win_rate}% Побед : {rsp_losse_rate}% Поражений")
                                    gamestats.append(f"Комбо за последнюю игру: {rsp_combo}, Лучшее комбо: {rsp_record_combo}")
                                
                                if eor_games > 1:
                                    gamestats.append(f"\n=== Орёл или решка? ===")
                                    gamestats.append(f"{eor_wins} Побед | {eor_losses} Поражений")
                                    gamestats.append(f"Комбо за последнюю игру: {eor_combo}, Лучшее комбо: {eor_record_combo}")
                                
                                gamestats.append("\n=== Крестики-нолики ===")
                                gamestats.append("Нет переменных, чтобы отобразить статистику")
                                
                                if gtn_games > 0:
                                    gamestats.append("\n=== Угадай число! ===")
                                    gamestats.append(f"Всего игр: {gtn_games}, Всего попыток: {gtn_trying}")
                                
                                if wordle_games > 0:
                                    gamestats.append("\n=== Вордли ===")
                                    gamestats.append(f"Всего игр: {wordle_games}. {wordle_win} Побед | {wordle_losse} Поражений")
                                
                                if rocket_score > 0:
                                    gamestats.append("\n=== Уклонись! ===")
                                    gamestats.append(f"Очки за последнюю игру: {rocket_score}, Лучшее комбо: {rocket_record}")
                                
                                if casino_wallet > 0:
                                    gamestats.append("\n=== Казино ===")
                                    gamestats.append(f"Деньги: {casino_wallet}")
                                
                                # Выводим статистику
                                for line in gamestats:
                                    print(line)
                                
                                # Сохранение
                                menu_settings_save = input("\nХотите сохранить свои статистики? ").strip().lower()
                                if menu_settings_save in yes:
                                    with open("stats.txt", "w", encoding="utf-8") as save_stats:
                                        save_stats.write("\n".join(gamestats))
                                    print("Статистика сохранена в файл 'stats.txt'")
                                elif menu_settings_save in no:
                                    print("\nЛадно...\n")

                            elif menu_settings_choice == 3:
                                try:
                                    with open('help.txt', 'r', encoding='utf-8') as help_file:
                                        for line in help_file:
                                            print(line.rstrip())  
                                        input("Конец руководства. Нажмите Enter...")                                        
                                except FileNotFoundError:
                                    print("Файл 'help.txt' не найден!")
                                except Exception as e:
                                    print(f"Ошибка чтения: {e}")
                            elif menu_settings_choice == 4:
                                with open('naming.txt', "w", encoding="utf-8") as naming_save:
                                    naming_save.write(name)
                                    print("Сохранение завершено!")
                            elif menu_settings_choice == 5:
                                try:
                                    with open('naming.txt', 'r', encoding='utf-8') as naming_load:
                                        naming = naming_load.readline().strip()
                                        name = naming
                                        print("Имя загруженно!")
                                except FileNotFoundError:
                                    print("'Файл нот фаунд'\n -Безымянный (Редкий Коробас) ")
                                except Exception as exc:
                                    print(f"'Эррор, эррор' -{exc}")
                            elif menu_settings_choice == 6:
                                menu_settings_color = input("Выберите цвет:\n"
                                                                "0. Белый (Стандарт)\n"
                                                                "1. Синий\n"
                                                                "2. Зелёный\n"
                                                                "3. Красный\n").upper().strip()
                                if menu_settings_color == "0":
                                    print(f"Выбран цвет {CLEAR}Белый")
                                elif menu_settings_color == "1":
                                    print(f"Выбран цвет {BLUE}Синий")
                                elif menu_settings_color == "2":
                                    print(f"Выбран цвет {GREEN}Зелёный")
                                elif menu_settings_color == "3":
                                    print(f"Выбран цвет {RED}Красный")
                            # elif menu_settings_choice == 2:
                            #     if deve == "True":
                            #         deve = "False"
                            #     elif deve == "False":
                            #         deve = "True"
                            elif menu_settings_choice == 7:
                                open_lobby()
                            elif menu_settings_choice == 8:
                                check_internet()
                            elif menu_settings_choice == 9:
                                return
                            elif menu_settings_choice == 0:
                                mainmenu()
                                break
                            else:
                                print("Ошибка! ")
                        except ValueError:
                            print("Ошибка! ")                                                
                else:
                    print("Ошибка: введите число от 0 до 9!")
                    
            except ValueError as ve:
                print(f"Ошибка: пожалуйста, введите число {ve}!")

if __name__ == "__main__":
    deve = "True" #Режим разработчика: Если переменная deve = "False", то этот режим не будет включен. надпись "developer_only" или "art_only" Поможет вам найти игры, в котором используется "Режим разработчика" 
    iq = "False" # Я выхожу
    name = input("\nНапишите своё имя (если не хотите, оставте поле пустым..):")
    if  len(name) == 0:
        try:
            with open('naming.txt', 'r', encoding='utf-8') as naming_load:
                naming = naming_load.readline().strip()
                name = naming
                print(f"Имя загруженно! {name}")
        except FileNotFoundError:
            name = "Гость"
            print("Привет, Гость!")
        except Exception as exc:
            name = "Гость"
            print("Привет, Гость!")       

    elif name == "dev":
        deve_attemps = 3
        deve_passwordlist = ["AOE","PATAPON","HL","BRAWLSTARS", "GTA", 
                            "PORTAL", "DAYOFDEFEAT", "EMPIRESEARTH", "HEARTSOFIRONIV", "PVZ", 
                            "TERRARIA", "LANORIE", "COMEDYCLUB", "CUPHEAD", "GRANNY", 
                            "MASANYA", "MINECRAFT", "GOREBOX", "THEFOREST", "DAYSZ", 
                            "TLOU", "GODOFWAR", "SPIDERMAN", "LBP", "GEOMETRYDASH", 
                            "TF2", "BOUNCEMASTERS", "MSM", "FNAF", "UNDERTALE", 
                            "ADULTTALE", "MYDARLINGCLUB",]
        deve_passwordindex = random.randint(0, len(deve_passwordlist))
        deve_passwordcorrect = deve_passwordlist[deve_passwordindex]

        while deve_attemps > 0:
            print("--==Код?==--")
            deve_artoputo = input(f"password{deve_passwordindex + 1}:")
            print(deve_artoputo,deve_passwordcorrect, deve_passwordindex)
            if deve_artoputo == deve_passwordcorrect:
                deve = "True"
                print("correct")
                break    
    else:
        print(f"Привет, {name}")
        deve = "False"
    # if iq == "False":
    deve = "True"
    mainmenu()