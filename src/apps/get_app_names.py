from database.requests_db import get_app_names_from_db

def show_apps():
    try:
        print("[+] Список ваших приложений: ")
        names = get_app_names_from_db()

        for i, name in enumerate(names, 1):
            print(f"[{i}] {name}")
            print()

    except Exception as e:
        print(f"[!] Ошибка: {e}")