https://www.gnu.org/software/emacs/refcards/pdf/refcard.pdf - Commands
# COMANDS
# C CONFIGURATION
# STRUCTURE


# COMANDS
* Run in terminal
  emacs -nw                 :: no window
  emacs -nw filename.txt    :: Open a specific file
  emacs &                   :: Running in the background

* Відкрити, зберегти, закрити
  C-x C-f         :: Відкрити файл (find-file)
  C-x C-s         :: Зберегти буфер (save-buffer)
  C-x C-w         :: Зберегти як... (write-file)
  C-x k           :: Закрити буфер (kill-buffer)

* Закрити

* Переміщення по буферу
*** C-f / C-b       :: На символ вперед/назад (forward/backward-char)
*** C-n / C-p       :: На рядок вниз/вгору (next/previous-line)
*** C-a / C-e       :: На початок/кінець рядка (move-beginning/end-of-line)
*** M-< / M->       :: На початок/кінець буфера (beginning/end-of-buffer)

* Редагування тексту
*** C-d             :: Видалити символ (delete-char)
*** M-d             :: Видалити слово (kill-word)
*** C-k             :: Видалити до кінця рядка (kill-line)
*** C-/ OR C-_      :: Скасувати (undo)
*** C-g             :: Скасувати поточну команду (keyboard-quit)

* Буфери та вікна
*** C-x b           :: Переключити буфер (switch-to-buffer)
*** C-x C-b         :: Список буферів (list-buffers)
*** C-x 2           :: Розділити вікно по горизонталі (split-window-below)
*** C-x 3           :: Розділити вікно по вертикалі (split-window-right)
*** C-x 1           :: Залишити поточне вікно (delete-other-windows)
*** C-x 0           :: Закрити поточне вікно (delete-window)

* Пошук та навігація (Search & Navigate)
*** C-s             :: Інкрементальний пошук вперед (isearch-forward)
*** C-r             :: Інкрементальний пошук назад (isearch-backward)
*** M-%             :: Пошук та заміна (query-replace)
*** M-g g           :: Перейти до рядка (goto-line)

* Робота з текстом (Text Manipulation)
** Виділення, копіювання, вставка
*** C-SPC           :: Встановити марку (set-mark-command)
*** C-w             :: Вирізати виділене (kill-region)
*** M-w             :: Копіювати виділене (kill-ring-save)
*** C-y             :: Вставити (yank)
*** M-y             :: Вставити з історії (yank-pop) - після C-y

* Регіони
*** C-x C-x         :: Поміняти марку і курсор місцями (exchange-point-and-mark)
*** C-x h           :: Виділити весь буфер (mark-whole-buffer)

* Робота з файлами та проектами (Files & Projects)
*** C-x d           :: Відкрити Dired (файловий менеджер) (dired)
*** M-x projectile-mode :: Менеджер проектів

* Перезавантаження налаштувань
*** eval-buffer         :: Перезавантаження без виключення.

* Корисні режими та пакети (Useful Modes & Packages)
** Magit (Git client)
*** C-x g           :: Відкрити статус Magit (magit-status)
*** s / u           :: Stage / Unstage файл
*** c c             :: Commit
*** p p             :: Push

* Org-mode
*** C-c C-t         :: Змінити статус TODO (org-todo)
*** C-c C-s         :: Запланувати дату (org-schedule)

* Корисні функції та налаштування (Custom Functions & Settings)
#+BEGIN_SRC emacs-lisp
;; Функція, щоб очистити буфер
(defun my/clear-buffer ()
  "Kill the current buffer."
  (interactive)
  (kill-buffer (current-buffer)))
(global-set-key (kbd "C-x k") 'my/clear-buffer)
#+END_SRC

* TODO: Команди для вивчення
- [ ] Ivy/Counsel/Swiper - для пошуку
- [ ] Ace-jump-mode - для швидкого переміщення
- [ ] Вивчити роботу з макросами (C-x ()

* Архів (Archive)
** C-x u           :: Стара команда для undo (тепер використовую C-/)



------------------------------------------------------------------------------------------


# C CONFIGURATION
## V1
;; === Налаштування для C/C++ ===
(setq c-default-style "linux")
(setq c-basic-offset 4)
(setq indent-tabs-mode nil) ; Використовувати пробіли замість табуляцій

;; Автоматичне закриття дужок
(electric-pair-mode 1)

;; Підсвічування синтаксису (сучасніша альтернатива global-font-lock-mode)
(global-font-lock-mode t)  ;; Це вже увімкнено за замовчуванням у сучасних Emacs

;; Автоматичне застосування налаштувань для C-файлів
(add-hook 'c-mode-common-hook  ;; Використовуємо спільний хук для C та C++
        (lambda ()
          (c-set-style "linux")
          (setq c-basic-offset 4)
          (setq indent-tabs-mode nil)))

;; Додаткові корисні налаштування для C/C++
(add-hook 'c-mode-common-hook
        (lambda ()
          (show-paren-mode 1)  ;; Підсвічування парних дужок
          (auto-fill-mode 0))) ;; Вимкнути автоматичний перенос рядків





## V2
;; === Налаштування для C/C++ ===
(setq c-default-style "linux")
(setq c-basic-offset 4)
(setq indent-tabs-mode nil) ; Використовувати пробіли замість табуляцій

;; Автоматичне закриття дужок
(electric-pair-mode 1)

;; Показати номери рядків
(global-display-line-numbers-mode t)

;; Покращене підсвічування парних дужок
(show-paren-mode 1)
(setq show-paren-style 'expression)  ;; Підсвічує ВЕСЬ вираз між дужками!

;; Автоматичне збереження при втраті фокусу
(add-hook 'focus-out-hook 'save-some-buffers)

;; Автоматичне застосування налаштувань для C-файлів
(add-hook 'c-mode-common-hook
          (lambda ()
            (c-set-style "linux")
            (setq c-basic-offset 4)
            (setq indent-tabs-mode nil)
            (auto-fill-mode 0)))


* Розширена версія
  ;; Автоматичне завершення дужок розширена версія:
  (setq electric-pair-pairs '(
      (?\" . ?\")
      (?\{ . ?\})
      (?\[ . ?\])
      (?\< . ?\>)
      (?\` . ?\`)
      (?\( . ?\))
  ))


## Via terminal
- Alt + X  або (Esc + X), ввести customize-group та Enter, ввести c.
- Ctrl + S - ввести basic offset і натискати Ctrl+s доки рядок не буде знайдений:
"Show Value C Basic Offset
   Amount of basic offset used by + and - symbols in ‘c-offsets-alist’. More"
- Show Value перемістити курсор на цей рядок і натиснути Enter.
- ( ) Override style settings: перевести курсор в душки, натиснути Enter.
- [ Apply and Save ] у верхній частині екрана. Перемістити курсор на неї - Enter. yes or no

## Via File
- nano ~/.emacs.d/init.el
- M-x find-file ~/.emacs.d/init.el


-----------------------------------------------------------------------------------------------




# STRUCTURE
~/.emacs.d/
  init.el - Emacs читає щоразу при запуску. Використовується для написання команд для налаштування.
