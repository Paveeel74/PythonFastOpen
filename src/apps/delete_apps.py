from database.requests_db import delete_app_from_db

def delete_app():
    name = input("[T] Введите ключевое название приложения,которое хотите удалить:\n[>] ")

    result = delete_app_from_db(name)

    if result:
        print(f"[+] Приложение {name} удалено!")

    else:
        print(f"[-] Приложение {name} не удалено.Возможно,приложение с таким названием не существует")