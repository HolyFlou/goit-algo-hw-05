import sys
from collections import Counter

def parse_log_line(line: str) -> dict:
    pieces = line.split(" ", 3)  # Розділяємо тільки перші 3 пробіли
    
    if len(pieces) < 4:
        # Якщо формат некоректний, повертаємо порожній словник
        return {}
    
    return {
        "date": pieces[0],
        "time": pieces[1],
        "level": pieces[2],
        "msg": pieces[3]
    }

def load_logs(file_path: str) -> list:
    try:
        with open(file_path, "r") as file:
            lines = [line.strip() for line in file.readlines() if line.strip()]
        
        parsed_lines = [parse_log_line(line) for line in lines]
        
        # Фільтруємо порожні словники (некоректні рядки)
        return [log for log in parsed_lines if log]
    
    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        sys.exit(1)

def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level.upper(), logs))

def count_logs_by_level(logs: list) -> dict:
    levels = [log["level"] for log in logs]
    counts = Counter(levels)
    
    # Створюємо результат з нульовими значеннями для всіх рівнів
    result = {
        "INFO": counts.get("INFO", 0),
        "DEBUG": counts.get("DEBUG", 0),
        "ERROR": counts.get("ERROR", 0),
        "WARNING": counts.get("WARNING", 0)
    }
    
    return result

def display_log_counts(counts: dict):
    print("\nРівень логування | Кількість")
    print("-----------------|----------")
    print(f"INFO             | {counts['INFO']}")
    print(f"DEBUG            | {counts['DEBUG']}")
    print(f"ERROR            | {counts['ERROR']}")
    print(f"WARNING          | {counts['WARNING']}")

def display_filtered_logs(logs: list, level: str):
    print(f"\nДеталі логів для рівня '{level}':")
    
    if not logs:
        print(f"Записів рівня {level} не знайдено.")
        return
    
    for log in logs:
        print(f"{log['date']}-{log['time']} - {log['msg']}")

def main():
    # Перевірка аргументів командного рядка
    if len(sys.argv) < 2:
        print("Використання: python script.py <шлях_до_файлу> [рівень_логування]")
        print("Рівень логування (необов'язково): INFO, ERROR, DEBUG, WARNING")
        sys.exit(1)
    
    file_path = sys.argv[1]
    filter_level = sys.argv[2].upper() if len(sys.argv) > 2 else None
    
    logs = load_logs(file_path)
    
    if not logs:
        print("Файл не містить коректних записів логів.")
        sys.exit(1)
    
    counts = count_logs_by_level(logs)
    display_log_counts(counts)
    
    # Якщо вказано рівень фільтрації, виводимо відфільтровані логи
    if filter_level:
        filtered_logs = filter_logs_by_level(logs, filter_level)
        display_filtered_logs(filtered_logs, filter_level)

if __name__ == "__main__":
    main()