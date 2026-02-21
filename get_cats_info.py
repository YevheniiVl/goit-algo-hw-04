from pathlib import Path


def get_cats_info(path):
    cats = []
    p = Path(path)
    try:
        with open(p, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    cat_id, name, age_str = parts
                    cats.append({
                        "id": cat_id.strip(),
                        "name": name.strip(),
                        "age": age_str.strip()
                    })
        return cats
    except FileNotFoundError:
        print("Не вдалося знайти файл")
        return 0, 0
    except (ValueError, IndexError):
        print("Помилка файлу")
        return 0, 0
    except Exception:
        print("Несподивана помилка")
        return 0, 0
