from database.requests_db import delete_combination_from_db

def delete_combination():
    try:
        name = input(f"[T] Введите название комбинации,которую хотите удалить:\n[>] ")

        result = delete_combination_from_db(name)

        if result:
            print(f"[+] Комбинация {name} удалена!")

        else:
            print(f"[-] Комбинация {name} не удалена.Возможно,такой комбинации не существует.")
    except Exception as e:
        print(f"[!] Ошибка: {e}")