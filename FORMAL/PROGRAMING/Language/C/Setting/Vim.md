Vim — це легкий, потужний і гнучкий текстовий редактор, який ідеально підходить для програмування на C завдяки своїй швидкості та підтримці плагінів. Нижче наведено покрокову інструкцію з встановлення Vim (або Neovim, сучасної альтернативи) та налаштування для роботи з C на Linux.

---

### Крок 1: Встановлення Vim або Neovim
1. **Встановлення Vim**:
   - На **Ubuntu/Debian**:
     ```bash
     sudo apt update
     sudo apt install vim
     ```
   - На **Fedora**:
     ```bash
     sudo dnf install vim
     ```

2. **Встановлення Neovim (рекомендується для сучаснішого досвіду)**:
   - На **Ubuntu/Debian**:
     ```bash
     sudo apt install neovim
     ```
   - На **Fedora**:
     ```bash
     sudo dnf install neovim
     ```
   - Альтернативно, для останньої версії Neovim:
     ```bash
     sudo add-apt-repository ppa:neovim-ppa/stable  # Для Ubuntu
     sudo apt update
     sudo apt install neovim
     ```

3. **Перевірка встановлення**:
   - Для Vim:
     ```bash
     vim --version
     ```
   - Для Neovim:
     ```bash
     nvim --version
     ```

4. **Запуск**:
   - Відкрийте Vim:
     ```bash
     vim
     ```
   - Або Neovim:
     ```bash
     nvim
     ```

---

### Крок 2: Встановлення компілятора GCC
Для програмування на C потрібен компілятор, наприклад, GCC.

1. **Встановлення GCC**:
   - На **Ubuntu/Debian**:
     ```bash
     sudo apt install build-essential
     ```
   - На **Fedora**:
     ```bash
     sudo dnf groupinstall "Development Tools"
     sudo dnf install gcc
     ```

2. **Встановлення GDB (для дебагінгу)**:
   - На **Ubuntu/Debian**:
     ```bash
     sudo apt install gdb
     ```
   - На **Fedora**:
     ```bash
     sudo dnf install gdb
     ```

3. **Перевірка**:
   - Переконайтеся, що GCC і GDB встановлені:
     ```bash
     gcc --version
     gdb --version
     ```

---

### Крок 3: Налаштування Vim/Neovim для програмування на C
Vim і Neovim використовують файл конфігурації для кастомізації. Для Vim це `~/.vimrc`, для Neovim — `~/.config/nvim/init.vim`.

1. **Створення конфігураційного файлу**:
   - Для Vim:
     ```bash
     touch ~/.vimrc
     vim ~/.vimrc
     ```
   - Для Neovim:
     ```bash
     mkdir -p ~/.config/nvim
     touch ~/.config/nvim/init.vim
     nvim ~/.config/nvim/init.vim
     ```

2. **Базові налаштування**:
   - Додайте до `~/.vimrc` (або `init.vim` для Neovim) наступні рядки:
     ```vim
     " Базові налаштування
     set number              " Показувати номери рядків
     set tabstop=4           " Розмір табуляції
     set shiftwidth=4        " Розмір відступу
     set expandtab           " Замінювати таби пробілами
     set autoindent          " Автоматичні відступи
     set smartindent         " Розумні відступи для C
     syntax on               " Увімкнути підсвітку синтаксису
     set encoding=utf-8      " Кодування UTF-8

     " Налаштування для C
     autocmd FileType c setlocal cindent
     autocmd FileType c setlocal formatoptions-=r  " Вимкнути автоформатування коментарів
     ```

3. **Встановлення менеджера плагінів**:
   - Для Vim рекомендується **vim-plug**. Для Neovim він також підходить.
   - Встановлення **vim-plug**:
     - Для Vim:
       ```bash
       curl -fLo ~/.vim/autoload/plug.vim --create-dirs \
           https://raw.githubusercontent.com/junegunn/vim-plug/master/plug.vim
       ```
     - Для Neovim:
       ```bash
       curl -fLo ~/.local/share/nvim/site/autoload/plug.vim --create-dirs \
           https://raw.githubusercontent.com/junegunn/vim-plug/master/plug.vim
       ```

4. **Встановлення плагінів**:
   - Додайте до `~/.vimrc` або `init.vim`:
     ```vim
     call plug#begin('~/.vim/plugged')  " Для Vim
     " call plug#begin('~/.local/share/nvim/plugged')  " Для Neovim

     " Плагіни для програмування на C
     Plug 'ycm-core/YouCompleteMe'  " Автодоповнення
     Plug 'dense-analysis/ale'      " Перевірка синтаксису
     Plug 'tpope/vim-commentary'    " Швидке коментування коду
     Plug 'preservim/nerdtree'      " Файловий менеджер

     call plug#end()
     ```
   - Збережіть файл і виконайте:
     ```vim
     :PlugInstall
     ```
     Це встановить зазначені плагіни.

5. **Налаштування YouCompleteMe (автодоповнення)**:
   - Для роботи **YouCompleteMe** потрібен компілятор і додаткові залежності:
     - На **Ubuntu/Debian**:
       ```bash
       sudo apt install build-essential cmake python3-dev
       ```
     - На **Fedora**:
       ```bash
       sudo dnf install cmake python3-devel
       ```
   - Скомпілюйте YouCompleteMe:
     ```bash
     cd ~/.vim/plugged/YouCompleteMe
     python3 install.py --clang-completer
     ```
     (Для Neovim: замість `~/.vim/plugged` використовуйте `~/.local/share/nvim/plugged`.)

6. **Налаштування ALE (перевірка синтаксису)**:
   - Додайте до `~/.vimrc` або `init.vim`:
     ```vim
     let g:ale_linters = {'c': ['gcc', 'clang']}
     let g:ale_fixers = {'c': ['clang-format']}
     let g:ale_fix_on_save = 1  " Автоматичне форматування при збереженні
     ```

7. **Налаштування дебагінгу**:
   - Для дебагінгу можна використовувати плагін **vimspector**:
     - Додайте до `~/.vimrc` або `init.vim`:
       ```vim
       Plug 'puremourning/vimspector'
       ```
     - Встановіть: `:PlugInstall`.
     - Налаштуйте vimspector для GDB:
       - Створіть файл `~/.vimspector.json` у папці проєкту:
         ```json
         {
           "configurations": {
             "Launch": {
               "adapter": "vscode-cpptools",
               "configuration": {
                 "request": "launch",
                 "program": "${workspaceRoot}/main",
                 "MIMode": "gdb",
                 "setupCommands": [
                   { "text": "-enable-pretty-printing", "ignoreFailures": true }
                 ]
               }
             }
           }
         }
         ```
     - Встановіть адаптер для C:
       ```vim
       :VimspectorInstall CodeLLDB
       ```

---

### Крок 4: Компіляція та запуск коду
1. **Створення тестового файлу**:
   - Відкрийте Vim/Neovim:
     ```bash
     vim main.c
     ```
   - Додайте код:
     ```c
     #include <stdio.h>
     int main() {
         printf("Hello, World!\n");
         return 0;
     }
     ```

2. **Компіляція**:
   - У Vim/Neovim виконайте:
     ```vim
     :!gcc -g main.c -o main
     ```
   - Або додайте швидку команду до `~/.vimrc` або `init.vim`:
     ```vim
     nnoremap <F5> :!gcc -g % -o %:r<CR>
     ```
     (Це компілює поточний файл при натисканні `F5`.)

3. **Запуск програми**:
   - Виконайте:
     ```vim
     :!./main
     ```
   - Або додайте швидку команду:
     ```vim
     nnoremap <F6> :!./%:r<CR>
     ```

4. **Дебагінг з Vimspector**:
   - Скомпілюйте з прапорцем `-g`:
     ```bash
     gcc -g main.c -o main
     ```
   - Запустіть дебагінг: `:VimspectorLaunch`.
   - Використовуйте клавіші:
     - `<F5>`: Запустити дебагінг.
     - `<F10>`: Крок із пропуском (step over).
     - `<F11>`: Крок у функцію (step into).

---

### Крок 5: Тестування
1. Відкрийте `main.c` у Vim/Neovim.
2. Натисніть `F5` для компіляції.
3. Натисніть `F6` для запуску програми.
4. Для дебагінгу використовуйте `:VimspectorLaunch` і клавіші для керування.

---

### Крок 6: Додаткові плагіни (опціонально)
- **vim-fugitive**: Для роботи з Git.
  ```vim
  Plug 'tpope/vim-fugitive'
  ```
- **nerdcommenter**: Для швидкого коментування.
  ```vim
  Plug 'scrooloose/nerdcommenter'
  ```
- **coc.nvim**: Альтернатива YouCompleteMe для автодоповнення.
  ```vim
  Plug 'neoclide/coc.nvim', {'branch': 'release'}
  ```

---

### Крок 7: Вирішення типових проблем
- **Vim/Neovim не запускається**:
  - Перевірте встановлення: `vim --version` або `nvim --version`.
  - Якщо використовуєте Snap, спробуйте встановити через `apt` або `dnf`.
- **Помилки компіляції**:
  - Переконайтеся, що GCC встановлено (`gcc --version`).
  - Перевірте правильність команд у `:make` або `:!gcc`.
- **YouCompleteMe не працює**:
  - Переконайтеся, що скомпілювали плагін із підтримкою C (`--clang-completer`).
  - Встановіть `clang`:
    ```bash
    sudo apt install clang
    ```

---

### Додаткові поради
- **Навчання Vim**: Використовуйте `vimtutor` для вивчення основ:
  ```bash
  vimtutor
  ```
- **Теми**: Додайте гарну тему, наприклад, **gruvbox**:
  ```vim
  Plug 'morhetz/gruvbox'
  colorscheme gruvbox
  ```
- **Документація**: Використовуйте `:help` у Vim/Neovim для довідки.
