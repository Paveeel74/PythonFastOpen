from database.requests_db import add_combination_to_db, get_app_names_from_db 
from apps.get_app_names import show_apps

def create_combination():
    try:
        combination_name = input("[T] Введите название комбинации,которую хотите создать:\n[>] ")

        names = get_app_names_from_db()

        if not names:
            print("[!] У вас нет сохранённых приложений!")
            return

        show_apps()

        apps_name = input("[T] Введите через ПРОБЕЛ приложения,которые хотите добавить в комбинацию:\n[>] ")

        apps_name = apps_name.split()

        for app in apps_name:
            if app not in names:
                print(f"[!] Приложение {app} не найдено!")
                return

        apps_name = " ".join(apps_name)



        add_combination_to_db(combination_name, apps_name)

        print(f"[+] Комбинация {combination_name} создана!")

    except Exception as e:
        print(f"[!] Ошибка {e}.")