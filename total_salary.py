from pathlib import Path

def total_salary(salary_file):
    total = 0
    count = 0
    p = Path(salary_file)
    try:
        with open(p, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    salary = float(parts[-1])
                    total += salary
                    count += 1
        average = total / count if count > 0 else 0
        return int(total), int(average)
    except FileNotFoundError:
        print("Не вдалося знайти файл")
        return 0, 0
    except (ValueError, IndexError):
        print("Помилка файлу")
        return 0, 0
    except Exception:
        print("Несподивана помилка")
        return 0, 0
