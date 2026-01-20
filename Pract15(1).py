import random

# Константы для символов лабиринта
CAN_GO = 0
WALL = 1
TRAP = "л"
COIN = "м"
EXIT = "ф"
ENEMY = "з"
ENTRY = "н"

# Константы для эмодзи
EMOJI_CAN_GO = "⬜"
EMOJI_WALL = "⬛"
EMOJI_TRAP = "🔷"
EMOJI_COIN = "🟡"
EMOJI_EXIT = "🟫"
EMOJI_ENEMY = "🐷"
EMOJI_ENTRY = "⭐"

# Генерация случайного лабиринта
print("Генерация случайного лабиринта...")

# Создаем список всех возможных элементов (кроме входа и выхода)
possible_elements = [CAN_GO, WALL, TRAP, COIN, ENEMY]

# Создаем 5 строк лабиринта с случайными элементами
first_row = [random.choice(possible_elements) for _ in range(5)]
second_row = [random.choice(possible_elements) for _ in range(5)]
third_row = [random.choice(possible_elements) for _ in range(5)]
fourth_row = [random.choice(possible_elements) for _ in range(5)]
fifth_row = [random.choice(possible_elements) for _ in range(5)]

# Объединяем все строки в один лабиринт
maze_rows = [first_row, second_row, third_row, fourth_row, fifth_row]

# Преобразуем лабиринт в строку для ввода
maze_string = ""
for row in maze_rows:
    for element in row:
        maze_string += str(element)

print(f"Строка лабиринта: {maze_string}")

# Задание 1.1: Вывод лабиринта в виде 5x5
print("\nЛабиринт в виде сетки 5x5:")
for i in range(0, 25, 5):
    row = maze_string[i:i+5]
    print(f"  {row}")

# Размещаем вход в случайной позиции в первом столбце
entry_row = random.randint(0, 4)
maze_rows[entry_row][0] = ENTRY
entry_position = (entry_row, 0)
print(f"\nВход 'н' находится на позиции: строка {entry_row}, столбец 0")

# Размещаем выход в случайной позиции в последнем столбце
exit_row = random.randint(0, 4)
maze_rows[exit_row][4] = EXIT
exit_position = (exit_row, 4)
print(f"Выход 'ф' находится на позиции: строка {exit_row}, столбец 4")

# Обновляем строку лабиринта после размещения входа и выхода
maze_string = ""
for row in maze_rows:
    for element in row:
        maze_string += str(element)

print("\nОбновленный лабиринт с входом и выходом:")
for i in range(0, 25, 5):
    row = maze_string[i:i+5]
    print(f"  {row}")

# Задание 1.4: Манхэттенское расстояние
entry_row, entry_col = entry_position
exit_row, exit_col = exit_position

manhattan_distance = abs(entry_row - exit_row) + abs(entry_col - exit_col)
print(f"\nМанхэттенское расстояние между входом и выходом: {manhattan_distance} шагов")

# Задание 1.5: Подсчет монет
coin_count = 0
for char in maze_string:
    if char == COIN:
        coin_count += 1

if coin_count > 0:
    coins_display = "🟡" * coin_count
    print(f"\nВ лабиринте можно собрать {coin_count} монет(у): {coins_display}")
else:
    print("В лабиринте нет \n")

# Задание 1.6: Расчет здоровья

# Начальное здоровье
initial_health = 100
health = initial_health

# Подсчет ловушек и врагов
trap_count = 0
enemy_count = 0

for char in maze_string:
    if char == TRAP:
        trap_count += 1
    elif char == ENEMY:
        enemy_count += 1

# Расчет урона
trap_damage = trap_count * 10
enemy_damage = enemy_count * 50
total_damage = trap_damage + enemy_damage

# Применение урона
health -= total_damage
if health < 0:
    health = 0

print(f"Начальное здоровье: {initial_health} HP")
print(f"Ловушек в лабиринте: {trap_count} (каждая отнимает 10 HP)")
print(f"Врагов в лабиринте: {enemy_count} (каждый отнимает 50 HP)")
print(f"Общий урон: {total_damage} HP")
print(f"Оставшееся здоровье: {health} HP")

# Визуализация здоровья сердечками
full_hearts = health // 10
empty_hearts = (initial_health - health) // 10

health_display = "♥" * full_hearts + "♡" * empty_hearts
print(f"Визуализация здоровья: {health_display}\n")

# Задание 1.7: Замена символов на эмодзи
# Создаем словарь для замены символов на эмодзи
emoji_map = {
    str(CAN_GO): EMOJI_CAN_GO,
    str(WALL): EMOJI_WALL,
    TRAP: EMOJI_TRAP,
    COIN: EMOJI_COIN,
    EXIT: EMOJI_EXIT,
    ENEMY: EMOJI_ENEMY,
    ENTRY: EMOJI_ENTRY
}

print("Лабиринт с эмодзи:")
for i in range(0, 25, 5):
    row_string = maze_string[i:i+5]
    emoji_row = ""
    for char in row_string:
        emoji_row += emoji_map[char]
    print(f"  {emoji_row}")