
### Крок 1: Встановлення Visual Studio Code
1. **Завантажити**:
   - https://code.visualstudio.com/
   - Версія для Linux (файл із розширенням `.deb` для Ubuntu/Debian або `.rpm` для Fedora/CentOS).

2. **Встановлення на Ubuntu/Debian**:
     ```
     cd ~/Downloads
     sudo dpkg -i code_*.deb
     ```
   - Проблеми з залежностями, виконайте:
     ```
     sudo apt-get install -f
     ```

3. **Встановлення на Fedora**:
     ```
     sudo rpm -i code_*.rpm
     ```

4. **Альтернативний спосіб (через Snap)**:
   - Якщо використовується дистрибутив із підтримкою Snap (наприклад, Ubuntu):
     ```
     sudo snap install --classic code
     ```

5. **Запуск VS Code**:
     ```
     code
     ```
   - Або з меню програм.

---

### Крок 2: Встановлення компілятора GCC
1. **Встановлення GCC**:
   - На Ubuntu/Debian:
     ```
     sudo apt update
     sudo apt install build-essential
     ```
     Пакет `build-essential` включає GCC, G++ та інші необхідні інструменти.
   - На Fedora:
     ```
     sudo dnf groupinstall "Development Tools"
     sudo dnf install gcc
     ```

2. **Перевірка встановлення**:
   - Перевірка версії GCC:
     ```
     gcc --version
     ```
   - Якщо команда видає версію (наприклад, `gcc (Ubuntu 11.4.0-1ubuntu1~22.04) 11.4.0`), компілятор встановлено.

3. **Встановлення GDB (для дебагінгу)**:
   - На Ubuntu/Debian:
     ```
     sudo apt install gdb
     ```
   - На Fedora:
     ```
     sudo dnf install gdb
     ```
   - Перевірте встановлення:
     ```
     gdb --version
     ```

---

### Крок 3: Налаштування VS Code для C
1. **Встановлення розширення C/C++**:
   - Відкрити VS Code.
   - Перейти до вкладки **Extensions** (іконка з квадратами на бічній панелі або `Ctrl+Shift+X`).
   - У пошуковому рядку ввести `C++` і встановти розширення **C/C++** від Microsoft.

2. **Створення робочої папки**:
     ```
     mkdir ~/c_project
     cd ~/c_project
     code .
     ```
   - Останній рядок відкриє VS Code у цій папці.

3. **Створення тестового файлу**:
     ```c
     #include <stdio.h>
     int main() {
         printf("Hello, World!\n");
         return 0;
     }
     ```

4. **Налаштування компіляції (`tasks.json`)**:
   - `Ctrl+Shift+B` (або **Terminal > Run Build Task**) і вибрати **Configure Build Task**.
   - Виберати **C/C++: gcc build active file**.
   - Це створить файл `.vscode/tasks.json`. Переконатись, що він виглядає так:
     ```json
     {
         "version": "2.0.0",
         "tasks": [
             {
                 "type": "cppbuild",
                 "label": "C/C++: gcc build active file",
                 "command": "/usr/bin/gcc",
                 "args": [
                     "-g",
                     "${file}",
                     "-o",
                     "${fileDirname}/${fileBasenameNoExtension}"
                 ],
                 "options": {
                     "cwd": "${fileDirname}"
                 },
                 "problemMatcher": ["$gcc"],
                 "group": {
                     "kind": "build",
                     "isDefault": true
                 }
             }
         ]
     }
     ```
   - **Пояснення**:
     - `-g` додає інформацію для дебагінгу.
     - `${file}` — це шлях до поточного файлу.
     - `-o ${fileDirname}/${fileBasenameNoExtension}` створює виконуваний файл із назвою, що відповідає імені файлу.

5. **Налаштування дебагінгу (`launch.json`)**:
   - Вкладка **Run and Debug** (`Ctrl+Shift+D`) натиснути **create a launch.json file**.
   - Виберати **C++ (GDB/LLDB)**.
   - Переконатись, що `launch.json` виглядає так:
     ```json
     {
         "version": "0.2.0",
         "configurations": [
             {
                 "name": "C/C++: gcc build and debug active file",
                 "type": "cppdbg",
                 "request": "launch",
                 "program": "${fileDirname}/${fileBasenameNoExtension}",
                 "args": [],
                 "stopAtEntry": false,
                 "cwd": "${fileDirname}",
                 "environment": [],
                 "externalConsole": false,
                 "MIMode": "gdb",
                 "setupCommands": [
                     {
                         "description": "Enable pretty-printing for gdb",
                         "text": "-enable-pretty-printing",
                         "ignoreFailures": true
                     }
                 ],
                 "preLaunchTask": "C/C++: gcc build active file"
             }
         ]
     }
     ```

---

### Крок 4: Тестування
1. **Компіляція**:
   - Зберегти файл `main.c` і натиснути `Ctrl+Shift+B`, щоб скомпілювати код.
   - У папці з’явиться виконуваний файл (наприклад, `main`).

2. **Запуск програми**:
     ```
     ./main
     ```
   - Або `F5` для запуску з дебагінгом.

3. **Дебагінг**:
   - Встановити точки зупинки (breakpoints), натиснувши ліворуч від номерів рядків у `main.c`.
   - `F5`, щоб запустити дебагінг. Можна переглядати значення змінних і керувати виконанням.

---

### Крок 5: Додаткові розширення (опціонально)
- **Code Runner**: Для швидкого запуску коду однією кнопкою.
- **C/C++ Themes**: Для покращення підсвітки синтаксису.
- **Bracket Pair Colorizer**: Для виділення парних дужок.
- **Prettier** або **Clang-Format**: Для форматування коду.

---

### Крок 6: Вирішення типових проблем
- **GCC не знайдено**:
  - Переконатись, що GCC встановлено (`gcc --version`).
  - Якщо ні, повторити Крок 2.
- **Помилки в `tasks.json` або `launch.json`**:
  - Перевірити шлях до компілятора (`/usr/bin/gcc`).
  - Переконайтись, що `preLaunchTask` у `launch.json` відповідає `label` у `tasks.json`.
- **Відсутній вивід у терміналі**:
  - Перевірити, чи `externalConsole` у `launch.json` встановлено в `false` для виведення в інтегрований термінал VS Code.

---

### Додаткові поради
- **CMake для великих проєктів**: Якщо робота з великими проєктами CMake. Встановити розширення **CMake Tools** у VS Code.
- **Документація**: Офіційна документація VS Code для C/C++ https://code.visualstudio.com/docs/languages/cpp.
