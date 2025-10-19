import time

def slow_print(text, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def show_inventory(inventory):
    if not inventory:
        slow_print("Ваш инвентарь пуст.")
    else:
        slow_print("Ваш инвентарь:")
        for index, item in enumerate(inventory, 1):
            slow_print(f"{index}. {item}")

def level_1(inventory, tasks):
    slow_print("Уровень 1: Собрать лекарственные травы для лекаря...")
    slow_print("Деревня атакована ядовитыми слизнями — монстрами, оставляющими смертельные раны.") 
    slow_print("Лекарь Айра не может вылечить пострадавших без трех редких трав: огненный корень") 
    slow_print(", лунный мох и светящаяся папоротника. Вам нужно собрать их в окрестностях деревни. ")
    
    while True:    
        slow_print("\nВыберите куда вы хотите попасть:")
        slow_print("1.1 Река")
        slow_print("1.2 Горный склон")
        slow_print("2.1 Старый дуб")
        slow_print("2.2 Болото")
        slow_print("3. Назад в деревню")
        slow_print("4. Проверить инвентарь")
        
        location = input("Введите номер локации: ").strip().lower()
        
        if location == "1.1":
            slow_print("Иногда ответы скрыты в воде.")
            slow_print("Вы замечаете блеск под камнем. Это кусок древнего щита с солнечным узором.")
            if "Щит (часть 1)" not in inventory:
                inventory.append("Щит (часть 1)")
                slow_print("Вы получили: Щит (часть 1)")
            else:
                slow_print("Вы уже забрали эту часть щита.")
                
        elif location == "1.2":
            slow_print("На горном склоне находится огненный корень")
            if "Огненный корень" not in inventory:
                inventory.append("Огненный корень")
                slow_print("Вы собрали огненный корень!")
                slow_print("Под корнем лежит обломок с выгравированным огнём.")
                if "Щит (часть 2)" not in inventory:
                    inventory.append("Щит (часть 2)")
                    slow_print("Вы получили: Щит (часть 2)")
            else:
                slow_print("Вы уже собрали эту траву...")
                
        elif location == "2.1":
            slow_print("У старого дуба находится лунный мох")
            if "Лунный мох" not in inventory:
                inventory.append("Лунный мох")
                slow_print("Вы собрали Лунный мох!")
                slow_print("Под корнями дуба мерцает кусок металла с лунным символом.")
                if "Щит (часть 3)" not in inventory:
                    inventory.append("Щит (часть 3)")
                    slow_print("Вы получили: Щит (часть 3)")
            else:
                slow_print("Вы уже собрали эту траву...")    
                
        elif location == "2.2":
            slow_print("В болоте присутствует нужная трава для лекаря.")
            
            # Проверка прогресса
            required_herbs = {"Огненный корень", "Лунный мох", "Светящийся папоротник"}
            if required_herbs.issubset(set(inventory)):
                slow_print("Вы осматриваете болото повнимательнее.")
                slow_print("Вода отступает, но под ней нет никаких следов древнего щита.")
                slow_print("Лекарь Айра говорила, что части спрятаны в тех же местах, что и травы — но не здесь.")
                slow_print("Вернитесь к реке, горному склону и старому дубу.")
            else:
                slow_print("Вы чувствуете, что здесь что-то скрыто, но не можете разглядеть детали.")
                slow_print("Возможно, нужно сначала собрать все три травы, чтобы увидеть больше.")
            
            slow_print("Но чтобы получить его, необходимо решить загадку:")
            attempts = 0
            while True:
                answer = input("Три листа, но не дерево, светит ночью, но не свеча. Что это? ").lower().strip()
                attempts += 1
                
                if answer == "папоротник":
                    if "Светящийся папоротник" not in inventory:
                        inventory.append("Светящийся папоротник")
                        slow_print("Вы собрали Светящийся папоротник!")
                    else:
                        slow_print("Вы уже собрали эту траву.")
                    break
                elif answer == "назад":
                    slow_print("Вы вернулись к выбору локации.")
                    break
                else:
                    if attempts >= 2:
                        slow_print("Подсказка: Это растение, которое растет в влажных местах.")
                    slow_print("Неправильный ответ. Попробуйте ещё раз.")
        
        elif location == "3":
            required_herbs = {"Огненный корень", "Лунный мох", "Светящийся папоротник"}
            if required_herbs.issubset(set(inventory)):
                tasks["herbs"] = True
                slow_print("Вы собрали все травы! Лекарь дает вам зелье защиты.")
                if "Зелье защиты" not in inventory:
                    inventory.append("Зелье защиты")
            
            # Сборка щита
            shield_parts = {"Щит (часть 1)", "Щит (часть 2)", "Щит (часть 3)"}
            if shield_parts.issubset(set(inventory)) and "Древний щит" not in inventory:
                inventory.append("Древний щит")
                slow_print("Части щита соединились в мощный артефакт!")
            
            slow_print("Вы вернулись в деревню!")
            return  
            
        elif location == "4":
            show_inventory(inventory)
            
        else:
            slow_print("Неверный выбор. Введите 1.1, 1.2, 2.1, 2.2, 3 или 4.")

def level_2(inventory, tasks):
    slow_print("Уровень 2: Защитить ворота деревни от стаи...")
    slow_print("Стая вепрей-тень атакует деревню! Чтобы удержать ворота, вам понадобится древний щит и зелье защиты.")
    
    # Проверка наличия необходимых предметов
    if "Древний щит" not in inventory or "Зелье защиты" not in inventory:
        slow_print("У вас недостаточно средств для защиты деревни.")
        slow_print("Вернитесь и соберите недостающие предметы.")
        return
    
    slow_print("\nВорота атакует Малгоша стаи!")
    slow_print("Она кричит: 'Никто не остановит нас!'")
    
    while True:
        slow_print("\nВыберите действие:")
        slow_print("1. Использовать древний щит")
        slow_print("2. Использовать зелье защиты")
        slow_print("3. Объединить силу щита и зелья")
        slow_print("4. Вернуться в деревню")
        
        action = input("Ваш выбор: ").strip()
        
        if action == "1":
            slow_print("Щит блокирует атаку, но без зелья его сила слабеет.")
        elif action == "2":
            slow_print("Зелье защищает вас, но не останавливает врага.")
        elif action == "3":
            slow_print("Вы соединяете силу щита и зелья!")
            slow_print("Золотой свет отражает атаку Малгоша...")
            slow_print("Она кричит: 'Как ты посмел?!' и исчезает.")
            tasks["Protect_gate"] = True
            slow_print("Вы спасли деревню!")
            return  # Выход в главное меню с победой
        elif action == "4":
            slow_print("Вы покидаете ворота и возвращаетесь в деревню.")
            slow_print("Малгоша кричит: 'Ты вернёшься, когда будешь готов!'\n")
            return  # Выход в главное меню БЕЗ победы
        else:
            slow_print("Неверная команда. Попробуйте ещё раз.")

def main():
    print("-------------------------------------------------------------------------------------------------")
    slow_print("Добро пожаловать в игру 'Спасение деревни'")
    slow_print("Деревни атакуют монстры, ты должен выполнять задания жителей")
    slow_print("Ты единственный, кто может им помочь... \n")
    
    inventory = []
    tasks = {
        "herbs": False,
        "Protect_gate": False
    }
    
    while not all(tasks.values()):
        slow_print("\nДоступные задания:")
        
        if not tasks["herbs"]:
            slow_print("1) Собрать лекарственные травы для лекаря")
        else:
            slow_print("1) [ВЫПОЛНЕНО] Собрать лекарственные травы для лекаря")
            
        if tasks["herbs"] and not tasks["Protect_gate"]:
            slow_print("2) [НОВОЕ ЗАДАНИЕ] Создание древнего щита и защита ворот деревни от стаи.")
        elif tasks["Protect_gate"]:
            slow_print("2) [ВЫПОЛНЕНО] Создание древнего щита и защита ворот деревни от стаи.")
        
        slow_print("3) Проверить инвентарь")
        slow_print("4) Выход из игры")
        
        choice = input("\nЧто вы хотите сделать? Выберите номер: ").strip()
        
        if choice == "1" and not tasks["herbs"]:
            level_1(inventory, tasks)
        elif choice == "2" and tasks["herbs"] and not tasks["Protect_gate"]:
            level_2(inventory, tasks)
        elif choice == "3":
            show_inventory(inventory)
        elif choice == "4":
            slow_print("Вы покинули деревню. Игра окончена :(")
            break
        else:
            slow_print("Неверный выбор или задание недоступно. Попробуйте еще раз.")
    
    if all(tasks.values()):
        slow_print("\nПоздравляем! Вы спасли деревню Эльдрик!")
        show_inventory(inventory)
        slow_print("Спасибо за игру!")

if __name__ == "__main__":
    main()