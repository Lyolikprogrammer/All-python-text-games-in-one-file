import random
from test1 import rsp
from test2 import eor
from test3 import kn
from test4 import gtn
from test5 import wordle
from test6 import rocket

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

def mainmenu():
        #Перемменые (Не путать iq с интелектом!)
        global name, iq
        #Игры
        global rsp_combo, rsp_wins, rsp_games, rsp_losses, rsp_record_combo, rsp_win_rate, rsp_losse_rate, rsp_win_rate #К-Н-Б
        global eor_wins, eor_losses, eor_record_combo, eor_combo, eor_games #ОИР
        global gtn_games, gtn_trying #УЧ
        global wordle_games, wordle_losse, wordle_wins #Вордли
        global rocket_lives, rocket_combo, rocket_live, rocket_record, rocket_score #Уклонись! 





        print("--- Добро пожаловать на 'ALL PYTHON GAMES' ---")
        print("-Главное меню-")
        print("1. Камень-ножницы-бумага")
        print("2. Орёл или решка?")
        print("3. Крестики-нолики")
        print("4. Угадай число!")
        print("5. Вордли")
        print("6. Уклонись!")
        
        print("9. Настройки")
        print("0. Выход")
        
        while True:
            try:
                menu_choice = int(input("Введите цифру из этого списка: ").strip())
                
                if menu_choice == 0:
                    iq = "True" #I'm quitting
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
                                print("=== СТАТИСТИКА ВСЕХ ИГР ===")
                                if not rsp_games == 1:
                                    print(f"\n=== Камень-ножницы-бумага ===\n{rsp_wins} Побед:{rsp_losses} Поражении = {rsp_win_rate}% Побед:{rsp_losse_rate}% Поражении,\n Комбо за последнюю игру: {rsp_combo}, Лучшее комбо: {rsp_record_combo}")
                                if not eor_games == 1:
                                    print(f"\n=== Орёл или решка? ===\n{eor_wins} Побед|{eor_losses} Поражении,\n Комбо за последнюю игру: {eor_combo}, Лучшее комбо: {eor_record_combo}")
                                print(f"\n=== Крестики-нолики ===\n нет переменных, что-бы отобразить статистику")
                                if not gtn_games == 0:
                                 print(f"\n=== Угадай число! ===\nВсего игр: {gtn_games}, Всего попыток: {gtn_trying}")
                                if not wordle_games == 0:
                                    print(f"\n=== Вордли ===\nВсего игр: {wordle_games}.  {wordle_win} Побед|{wordle_losse} Поражении")
                                if not rocket_score == 0:
                                    print(f"\n=== Уклонись! ===\n Очки за последнюю игру: {rocket_score} Лучшее комбо: {rocket_record}")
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
                    
            except ValueError:
                print("Ошибка: пожалуйста, введите число (1, 2 или 3)!")

if iq == "False":
    mainmenu()