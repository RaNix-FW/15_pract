# Этап 1: База растений
def stage_1():
    print("=== Этап 1: База растений ===")

    # Ввод данных о растениях
    plants_input = input("Введите данные о растениях (Название цвет размер рост, ...): ")

    # Разделение строки на отдельные растения
    plants = plants_input.split(", ")

    print("\nРастения на ферме:")
    # Вывод каждого растения в отдельной строке
    for plant in plants:
        print(plant)


# Этап 2: Проверка возможности скрещивания
def stage_2():
    print("\n=== Этап 2: Проверка возможности скрещивания ===")

    # Ввод списка возможных гибридов
    hybrids_input = input("Введите список возможных гибридов (Название1+Название2=Гибрид1; ...): ")

    # Ввод двух растений для скрещивания
    plants_to_cross = input("Введите два названия растений для скрещивания (через пробел): ").split()

    # Разделение введенных растений
    plant1, plant2 = plants_to_cross[0], plants_to_cross[1]

    # Разделение строки гибридов на отдельные пары
    hybrids_list = hybrids_input.split(";")

    # Удаление пустых строк, если они есть
    hybrids_list = [h for h in hybrids_list if h]

    # Флаг для отслеживания найденного гибрида
    hybrid_found = False
    hybrid_name = ""

    # Проверка всех возможных гибридов
    for hybrid in hybrids_list:
        # Разделение на родительские растения и гибрид
        parts = hybrid.split("=")
        if len(parts) == 2:
            parents_part, result_hybrid = parts[0], parts[1]

            # Разделение родительских растений
            parents = parents_part.split("+")

            # Проверка пары в обоих порядках
            if (plant1 in parents and plant2 in parents):
                hybrid_found = True
                hybrid_name = result_hybrid
                break

    # Вывод результата
    if hybrid_found:
        print(f"Получен гибрид: {hybrid_name}")
    else:
        print("Эти растения нельзя скрестить")

    return hybrid_found, plant1, plant2


# Этап 3: Определение характеристик гибрида
def stage_3():
    print("\n=== Этап 3: Определение характеристик гибрида ===")

    # Ввод данных первого растения
    plant1_name = input("Введите название первого растения: ")
    plant1_chars = input(f"Введите характеристики для {plant1_name} (цвет размер рост): ").split()

    # Проверка корректности ввода
    if len(plant1_chars) != 3:
        print("Ошибка: нужно ввести 3 характеристики (цвет размер рост)")
        return

    plant1_color, plant1_size, plant1_growth = plant1_chars

    # Ввод данных второго растения
    plant2_name = input("Введите название второго растения: ")
    plant2_chars = input(f"Введите характеристики для {plant2_name} (цвет размер рост): ").split()

    # Проверка корректности ввода
    if len(plant2_chars) != 3:
        print("Ошибка: нужно ввести 3 характеристики (цвет размер рост)")
        return

    plant2_color, plant2_size, plant2_growth = plant2_chars

    # Этап 3.1: Определение цвета гибрида
    # Сравнение названий в алфавитном порядке
    if plant1_name.lower() <= plant2_name.lower():
        hybrid_color = plant1_color
    else:
        hybrid_color = plant2_color

    print(f"\n3.1 Цвет гибрида: {hybrid_color}")

    # Этап 3.2: Определение размера гибрида
    # Создаем словарь для сравнения размеров
    size_order = {"малый": 1, "средний": 2, "крупный": 3}

    if plant1_size == plant2_size:
        hybrid_size = plant1_size
    else:
        # Получаем порядковые номера размеров
        size1_order = size_order.get(plant1_size, 0)
        size2_order = size_order.get(plant2_size, 0)

        # Определяем порядок вывода (от меньшего к большему)
        if size1_order < size2_order:
            hybrid_size = f"{plant1_size}/{plant2_size}"
        else:
            hybrid_size = f"{plant2_size}/{plant1_size}"

    print(f"3.2 Размер гибрида: {hybrid_size}")

    # Этап 3.3: Определение скорости роста гибрида
    # Создаем словарь для сравнения скоростей роста
    growth_order = {"медленный": 1, "средний": 2, "быстрый": 3}

    # Получаем порядковые номера скоростей роста
    growth1_order = growth_order.get(plant1_growth, 0)
    growth2_order = growth_order.get(plant2_growth, 0)

    # Выбираем наименьшую скорость (с наименьшим номером)
    if growth1_order <= growth2_order:
        hybrid_growth = plant1_growth
    else:
        hybrid_growth = plant2_growth

    print(f"3.3 Скорость роста гибрида: {hybrid_growth}")

    # Итоговые характеристики гибрида
    print(f"\nИтоговые характеристики гибрида:")
    print(f"Цвет: {hybrid_color}")
    print(f"Размер: {hybrid_size}")
    print(f"Скорость роста: {hybrid_growth}")


# Основная функция для запуска всех этапов
def main():
    print("Добро пожаловать в 'Симулятор фермы'!")
    print("=" * 50)

    # Запуск этапов по порядку
    stage_1()

    # Запускаем этап 2 и получаем результат
    can_cross, plant1, plant2 = stage_2()

    # Если скрещивание возможно, запускаем этап 3
    if can_cross:
        stage_3()
    else:
        print("Скрещивание невозможно, этап 3 пропускается.")


# Запуск программы
if __name__ == "__main__":
    main()