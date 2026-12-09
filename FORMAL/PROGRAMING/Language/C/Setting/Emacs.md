### Крок 1: Встановлення Emacs
Emacs доступний у більшості дистрибутивів Linux.
  **Debian**
     ```
     sudo apt update
     sudo apt install emacs
     ```

  **Fedora**
     ```
     sudo dnf install emacs
     ```

  **Через Snap (альтернативний спосіб)**:
     ```
     sudo snap install emacs --classic
     ```

  **Перевірка встановлення**
     ```
     emacs
     ```
   - Відкрити в терміналі без графічного інтерфейсу:
     ```
     emacs -nw
     ```
   - Перевірити версію:
     ```
     emacs --version
     ```

---

### Крок 2: Встановлення компілятора GCC
  **Debian**
     ```
     sudo apt install build-essential
     ```

  **Fedora**
     ```
     sudo dnf groupinstall "Development Tools"
     sudo dnf install gcc
     ```

  **Перевірка**
    ```
    gcc --version
    ```
---


### Крок 3: Встановлення компілятора GDB
  **Debian**
    ```
    sudo apt install gdb
    ```

  **Fedora**
    ```
    sudo dnf install gdb
    ```

  **Перевірка**
    ```
    gdb --version
    ```




### Крок 3: Налаштування Emacs для програмування на C
Emacs має вбудовану підтримку C, але її можна значно покращити за допомогою плагінів і конфігурації.

1. **Відкриття конфігураційного файлу Emacs**:
   - Emacs використовує файл `~/.emacs` або `~/.config/emacs/init.el` для налаштувань.
   - Відкрити його в Emacs:
     ```
     emacs ~/.emacs
     ```
   - Якщо файл не існує, створити його.

2. **Базові налаштування для C**:
   - Додати наступні рядки до `~/.emacs` для покращення роботи з C:
     ```emacs-lisp
     ;; Включення підсвітки синтаксису
     (global-font-lock-mode t)

     ;; Налаштування відступів для C
     (setq c-default-style "linux"
           c-basic-offset 4)

     ;; Автоматичне форматування при натисканні Enter
     (add-hook 'c-mode-hook
               (lambda ()
                 (local-set-key (kbd "RET") 'newline-and-indent)))

     ;; Увімкнення автодоповнення
     (setq-default indent-tabs-mode nil)
     ```

3. **Встановлення пакетів для розширення функціоналу**:
   - Emacs використовує систему пакетів для встановлення плагінів.
   - Додати джерела пакетів до `~/.emacs`:
     ```emacs-lisp
     (require 'package)
     (add-to-list 'package-archives '("melpa" . "https://melpa.org/packages/") t)
     (package-initialize)
     ```

   - Встановити необхідні пакети:
     - **company** (для автодоповнення):
       1. Натиснути `M-x` (Alt+x) і ввести `package-install`, потім `company`.
       2. Додати до `~/.emacs`:
          ```emacs-lisp
          (global-company-mode t)
          ```
     - **lsp-mode** (для інтеграції з мовним сервером):
       1. Встановити: `M-x package-install lsp-mode`.
       2. Додати до `~/.emacs`:
          ```emacs-lisp
          (require 'lsp-mode)
          (add-hook 'c-mode-hook 'lsp)
          ```

     - **flycheck** (для перевірки синтаксису):
       1. Встановити: `M-x package-install flycheck`.
       2. Додати до `~/.emacs`:
          ```emacs-lisp
          (global-flycheck-mode t)
          ```

4. **Встановлення мовного сервера для C (ccls або clangd)**:
   - Для розумного автодоповнення та аналізу коду потрібен мовний сервер.
   - Встановити `ccls`:
     - Debian:
       ```
       sudo apt install ccls
       ```
     - Fedora:
       ```
       sudo dnf install ccls
       ```
   - Або встановити `clangd` (альтернатива):
     ```
     sudo apt install clangd
     ```
   - Налаштувати `lsp-mode` для використання `ccls` або `clangd`:
     ```emacs-lisp
     (setq lsp-prefer-flymake nil) ; Використовувати Flycheck замість Flymake
     ```

5. **Налаштування дебагінгу з GDB**:
   - Emacs має вбудований інтерфейс для GDB (`gdb-mi`).
   - Додати до `~/.emacs`:
     ```emacs-lisp
     (setq gdb-many-windows t) ; Для зручного інтерфейсу дебагінгу
     ```
   - Запустити дебагінг:
     1. Скомпілювати програму з прапорцем `-g`:
        ```bash
        gcc -g main.c -o main
        ```
     2. У Emacs натиснути `M-x gdb`, ввести `gdb -i=mi main`.
     3. Використовувати команди GDB (наприклад, `break`, `run`, `next`).

---

### Крок 4: Компіляція та запуск коду
1. **Створення тестового файлу**:
   - Створити файл `main.c`:
     ```c
     #include <stdio.h>
     int main() {
         printf("Hello, World!\n");
         return 0;
     }
     ```

2. **Компіляція**:
   - Використовувати команду `M-x compile` і ввести:
     ```
     gcc -g main.c -o main
     ```
   - Або налаштувати швидкий доступ у `~/.emacs`:
     ```emacs-lisp
     (global-set-key (kbd "<f5>") (lambda ()
                                    (interactive)
                                    (compile "gcc -g main.c -o main")))
     ```

3. **Запуск програми**:
   - Використовувати `M-x shell-command` і ввести:
     ```
     ./main
     ```
   - Або додати швидкий запуск:
     ```emacs-lisp
     (global-set-key (kbd "<f6>") (lambda ()
                                    (interactive)
                                    (shell-command "./main")))
     ```

---

### Крок 5: Тестування
1. Відкрити `main.c` у Emacs.
2. Натиснути `F5`
3. Натиснути `F6` для запуску програми.
4. Для дебагінгу:
   - Натиснути `M-x gdb`, ввести `gdb -i=mi main`.
   - Встановити точки зупинки командою `break main` і запустити програму (`run`).

---

### Крок 6: Додаткові плагіни та налаштування
- **Projectile**: Для керування проєктами.
  - Встановити: `M-x package-install projectile`.
  - Додати:
    ```emacs-lisp
    (projectile-mode +1)
    (define-key projectile-mode-map (kbd "C-c p") 'projectile-command-map)
    ```
- **Magit**: Для інтеграції з Git.
  - Встановити: `M-x package-install magit`.
- **Yasnippet**: Для шаблонів коду.
  - Встановити: `M-x package-install yasnippet`.

---

### Крок 7: Вирішення типових проблем
- **Emacs не запускається**:
  - Перевірити встановлення: `emacs --version`.
  - Якщо використовуєте Snap, спробуйте встановити через `apt` або `dnf`.
- **Помилки компіляції**:
  - Переконайтеся, що GCC встановлено (`gcc --version`).
  - Перевірте правильність команди в `M-x compile`.
- **LSP не працює**:
  - Переконайтеся, що `ccls` або `clangd` встановлено.
  - Перезапустіть Emacs після встановлення плагінів: `M-x restart-emacs`.

---

### Додаткові поради
- **Навчання гарячих клавіш**: Emacs має багато комбінацій. Використовуйте `C-h t` для вбудованого туториалу.
- **Кастомізація**: Додавайте теми (наприклад, `doom-themes`) для кращого вигляду:
  ```emacs-lisp
  (use-package doom-themes
    :ensure t
    :config
    (load-theme 'doom-one t))
  ```
- **Документація**: (`C-h i`)  [emacs.org](https://www.gnu.org/software/emacs/).
