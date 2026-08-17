import os
from database.requests_db import get_app_path
import subprocess

def run_app():
    try:

        name = input("[T] Введите ключевое название: \n[>] ")

        path = get_app_path(name)

        if path is None:
            print("[!] Приложение не найдено.")
            return


        if not os.path.exists(path):
            print("[!] Приложение не найдено по сохраненному пути.")
            return

        subprocess.Popen(path)
        print("[+] Успешно!")

    except Exception as e:
         print(f"[!] Ошибка {e}.")    


        