import random
# import winsound

deve = "False" #Режим разработчика: Если переменная deve = "False", то этот режим не будет включен. надпись "developer_only" или "art_only" Поможет вам найти игры, в котором используется "Режим разработчика" 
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
    print("Дебаггер...")
    deve = "True"    
else:
    print(f"Привет, {name}")
    deve = "False"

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

#ANSI ЦВЕТА
# Обычные цвета (30-37)
# BLACK = '\033[30m'
# RED = '\033[31m'
# GREEN = '\033[32m'
# YELLOW = '\033[33m'
# BLUE = '\033[34m'
# MAGENTA = '\033[35m'
# CYAN = '\033[36m'
# WHITE = '\033[37m'

# Яркие цвета (90-97)
# BRIGHT_BLACK = '\033[90m'
# BRIGHT_RED = '\033[91m'
# BRIGHT_GREEN = '\033[92m'
# BRIGHT_YELLOW = '\033[93m'
# BRIGHT_BLUE = '\033[94m'
# BRIGHT_MAGENTA = '\033[95m'
# BRIGHT_CYAN = '\033[96m'
# BRIGHT_WHITE = '\033[97m'

def rsp():
    print("=== Добро пожаловать в 'камень, ножницы и бумага' ===")
    global rsp_combo, rsp_wins, rsp_games, rsp_losses, rsp_record_combo, rsp_win_rate, rsp_losse_rate, rsp_win_rate

    while True:
        print(f"\n=== РАУНД {rsp_games} ===")
        print(f"Поражении: {rsp_losses} Выйгрышей: {rsp_wins}")
        bot_choise = random.randint(1, 3)
        if deve == "False": #developer_only
            choise = int(input(f"что вы выбираете? \n1.Камень\n2.Ножницы\n3.Бумага\n4.Выход\n").strip())
        else:
            choise = int(input(f"что вы выбираете? {bot_choise}\n1.Камень\n2.Ножницы\n3.Бумага\n4.Выход\n").strip())
        

        if choise == 1 and bot_choise == 2:
            rsp_combo += 1
            print(f"Вы выйграли!\nКомбо:{rsp_combo}")
            rsp_games += 1
            rsp_wins +=1
        elif choise == 2 and bot_choise == 3:
            rsp_combo += 1
            print(f"Вы выйграли!\nКомбо:{rsp_combo}")
            rsp_games += 1
            rsp_wins +=1
        elif choise == 3 and bot_choise == 1:
            rsp_combo += 1
            print(f"Вы выйграли!\nКомбо:{rsp_combo}")
            rsp_games += 1
            rsp_wins +=1
        
        elif rsp_combo >> rsp_record_combo:
            rsp_record_combo = rsp_combo 

        elif choise == 4 :
            rsp_win_rate = (rsp_wins / rsp_games) * 100
            rsp_losse_rate = (rsp_losses / rsp_games) * 100

            print(f"=== СТАТИСТИКА ===\n Процент побед: {rsp_win_rate:.1f}% Процент поражении: {rsp_losse_rate:.1f}% \nЛучшее комбо: {rsp_record_combo} ")
            with open('rsp_stats.txt', 'w', encoding='utf-8') as rsp_stat:
                rsp_stat.write(f'Комбо {rsp_combo}, {rsp_record_combo}| Выйгрыш/проигрыш: {rsp_wins}/{rsp_win_rate:.1f}%| {rsp_losses}/{rsp_losse_rate:.1f}% ')
                print("Ваша статистика саписанна в файле 'rsp_stat' ")
            
            input("Нажмите enter, что-бы закрыть игру...")
            mainmenu()

        else:
            rsp_combo = 0
            print(f"Вы проиграли!")
            rsp_games += 1
            rsp_losses += 1

def eor():
    print(f"=== Добро пожаловать в 'Орёл или решка?' {name}! \n")
    
    global eor_combo, eor_wins, eor_games, eor_losses, eor_record_combo, eor_win_rate, eor_losse_rate, eor_win_rate
    

    while True:

        print(f"=== РАУНД {eor_games} ===\n Победа: {eor_wins} \n Поражение: {eor_losses}")
        print("\n1. Орёл \n2. Решка \n3. Выход!")
        money = random.randint(1,2)
        
        if deve == "False":
            eor_choise = int(input(f"{name}, Орёл или решка?").strip())
        else:
            eor_choise = int(input(f"{name}, Орёл или решка? {money}").strip())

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
                print("Ошибка: введено неверное значение!")
        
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
    global wordle_games, wordle_win, wordle_losse
    wordle_engwords = ["HELLO", "WORLD", "CRANE", "BREAD", "GIVER", "GREAT", "NEVER"]
    wordle_ruswords = [
        "АПЕЛЬ", "БАГОР", "БЕРЕГ", "ВЕСНА", "ВОРОН",
        "ГАРАЖ", "ГОРОД", "ДОСКА", "ДРУГА", "ЕЗДАЛ",
        "ЖУКИТ", "ЗАБОР", "ЗВЕНО", "ИГРАЛ", "КАНАТ",
        "КОШКА", "ЛЕСОК", "МАЙКА", "МОРЕХ", "НОМЕР",
        "ОСТРО", "ПАРОМ", "ПТИЦА", "РАДАР", "РОМАН",
        "САРАЙ", "СЕТКА", "СОСНА", "ТАНЕЦ", "ТРАВА",
        "УЛИЦА", "ФИАЛК", "ХЛЕБЬ", "ЦАРЬК", "ЧАШКА",
        "ШКОЛА", "ЩУКАТ", "ЭХОЛА", "ЮННАТ", "ЯГОДА"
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
            mainmenu()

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
    # while True:
    #     casino_want_sounds = input("Вы хотите, что-бы игра ИЗДАВАЛА звуковые эффекты?")
    #     if casino_want_sounds in casino_yes:
    #         casino_sounds = 1
    #         # winsound.MessageBeep()
    #         # winsound.Beep(750,500)
    #         # winsound.Beep(750,500)
    #         # winsound.Beep(750,200)
    #         # winsound.Beep(500,200)
    #         # winsound.Beep(450,500)
    #         break
    #     elif casino_want_sounds in casino_no:
    #         casino_sounds = 0
    #         break
    #     else:
    #         # if casino_sounds == 1:
    #         #     winsound.Beep(1000, 200)
    #         #     winsound.Beep(1000, 200)
    #         #     winsound.Beep(1000, 200)
    #         print("Ошибка!")
    while True:
        while True:
            try:
                print(f"\n=== БАЛАНС {casino_wallet}$ ===")
                casino_bet = int(input("Введите сумму ставки").strip())
                if casino_bet < 0:
                    # if casino_sounds == 1:
                    #     winsound.Beep(1000, 200)
                    #     winsound.Beep(1000, 200)
                    #     winsound.Beep(1000, 200)
                    print("Ошибка!")
                elif casino_bet > casino_wallet:
                    # if casino_sounds == 1:
                    #     winsound.Beep(1000, 200)
                    #     winsound.Beep(1000, 200)
                    #     winsound.Beep(1000, 200)
                    print(f"У вас {casino_wallet}$!")
                else:
                    break
            except ValueError:
                # if casino_sounds == 1:
                #     winsound.Beep(1000, 200)
                #     winsound.Beep(1000, 200)
                #     winsound.Beep(1000, 200)
                print("Ошибка!")
        slot1 = random.choice(symbols)
        slot2 = random.choice(symbols)
        slot3 = random.choice(symbols)
        print("Крутим!")
        # for i in range(5):
        #     if casino_sounds == 1:
        #         winsound.Beep(600 + i*100, 100)
        # print(slot1 + slot2 + slot3)
        if slot1 == slot2 or  slot3 == slot2 or slot1 == slot3:
            casino_wallet *= 3
            print(f"=-{slot1}|{slot2}|{slot3}-=")
            print("=== 3x! ===")
        elif slot1 == slot2 == slot3:
            print(f"==--{slot1}|{slot2}|{slot3}--==")
            casino_wallet *= 10
            # if casino_sounds == 1:
            #     winsound.Beep(1000, 200)
            #     winsound.Beep(1000, 200)
            #     winsound.Beep(1000, 200)
            print("===-- 10x !ДЖЕКПОТ! x10 --===")

        else:
            print(f"О нет! Вы поиграли!")
            casino_wallet -= casino_bet
            # if casino_sounds == 1:
            #     winsound.Beep(750, 1000)
            #     winsound.Beep(500, 1000)
        
        casino_want_2play = input("Вы готовы играть?")
        if casino_want_2play in casino_yes and casino_wallet <= 0:
            print("О нет! У вас нету больше денег!")
            with open("money.wallet", "w") as casino_wallet_close:
                casino_wallet_close.write(str(casino_wallet))  
                print(f"Файл записан! Баланс: {casino_wallet}$") 
            input("Нажмите на Enter, что-бы продолжить")
            # if casino_sounds == 1:
            #     winsound.Beep(750, 1000)
            #     winsound.Beep(500, 1000)
            mainmenu()
        elif casino_want_2play in casino_no:
            with open("money.wallet", "w") as casino_wallet_close:
                casino_wallet_close.write(str(casino_wallet))  
                print(f"Файл записан! Баланс: {casino_wallet}$") 
            input("Нажмите на Enter, что-бы продолжить")
            # if casino_sounds == 1:
            #     winsound.Beep(750, 1000)
            #     winsound.Beep(500, 1000)
            mainmenu()

def mainmenu():
        #Перемменые (Не путать iq с интелектом!)
        global name, iq
        #Игры
        global rsp_combo, rsp_wins, rsp_games, rsp_losses, rsp_record_combo, rsp_win_rate, rsp_losse_rate, rsp_win_rate #К-Н-Б
        global eor_wins, eor_losses, eor_record_combo, eor_combo, eor_games #ОИР
        global gtn_games, gtn_trying #УЧ
        global wordle_games, wordle_losse, wordle_wins #Вордли
        global rocket_lives, rocket_combo, rocket_live, rocket_record, rocket_score #Уклонись!
        global casino_wallet 

        yes = ["y", "yes", "д", "да", "ага", "конечно",]
        no = ["n", "no", "н", "нет", "неа", "не",]

        print("--- Добро пожаловать на 'ALL PYTHON GAMES' ---")
        print("-Главное меню-")
        print("1. Камень-ножницы-бумага")
        print("2. Орёл или решка?")
        print("3. Крестики-нолики")
        print("4. Угадай число!")
        print("5. Вордли")
        print("6. Уклонись!")
        print("7. Казик")
        print("9. Настройки")
        print("0. Выход")
        
        while True:
            try:
                menu_choice = int(input("Введите цифру из этого списка: ").strip())
                
                if menu_choice == 0:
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
                    casino()
                    print("Выбранна игра: Казик!")
                    break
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
                            # print("6. Поменять цвет логов (строк)")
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
                                    print("Создайте файл help.txt с инструкциями")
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
                            # elif menu_settings_choice == 6:
                            #     print("Выбран цвет \033[92mЗелёный")
                            #     input("\033[0mНажмите на Enter, что-бы продолжить \033[92m")

                            # elif menu_settings_choice == 2:
                            #     if deve == "True":
                            #         deve = "False"
                            #     elif deve == "False":
                            #         deve = "True"
                            elif menu_settings_choice == 0:
                                mainmenu()
                            else:
                                print("Ошибка! ")
                        except ValueError:
                            print("Ошибка! ")                                                
                elif menu_choice == 0:
                    break
                else:
                    print("Ошибка: введите число от 1 до 3!")
                    
            except ValueError as ve:
                print(f"Ошибка: пожалуйста, введите число {ve}(1, 2 или 3)!")


if __name__ == "__main__":
    if iq == "False":
        mainmenu()