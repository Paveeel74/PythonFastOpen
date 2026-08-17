from database.requests_db import get_all_combination_from_db

def show_all_names_from_combination():
    try:
        print("[+] Список ваших комбинаций: ")
        names = get_all_combination_from_db()

        for i,(name, apps) in enumerate(names, 1):
            print(f"[{i}] {name} -> {apps}")
            print()

    except Exception as e:
        print(f"[!] Ошибка: {e}.")