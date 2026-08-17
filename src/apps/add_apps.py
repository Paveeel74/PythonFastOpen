from tkinter import Tk, filedialog
from database.requests_db import add_app_to_db


def add_app():
    try:
        input_name = input("[T] Укажите ключевое название,по которому будет открываться программа: \n[>] ").strip()

        if not input_name:
            print("[!] Название не может быть пустым!")
            return

        root = Tk()
        root.withdraw()

        file_path = filedialog.askopenfilename(
            title="Выберите файл",
            filetypes=[
                (
                    "Программы и скрипты",
                    "*.exe *.bat *.cmd"
                )
            ]
        )

        root.destroy()

        if not file_path:
            print("[!] Файл не выбран!")
            return

        
        add_app_to_db(input_name, file_path)
        print("[+] Успешно!")
            



    except ValueError:
        print("[!] Ошибка! Проверьте свой ввод!")

