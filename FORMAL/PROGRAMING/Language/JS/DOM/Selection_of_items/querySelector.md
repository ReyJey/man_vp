### `document.querySelector()` ###


`document.querySelector()` – це метод для пошуку **першого** HTML-елемента, який відповідає CSS-селектору.  

---

### Синтаксис:
```javascript
let element = document.querySelector("селектор");
```
- `селектор` – це будь-який CSS-селектор (`#id`, `.class`, `tag`, `[attr]`, тощо).  
- Повертає перший знайдений елемент або `null`, якщо нічого не знайдено.  

---



###  Приклади використання:

 **Знайти елемент за `id`**  
```javascript
let title = document.querySelector("#main-title"); // <h1 id="main-title">...</h1>
```


 **Знайти елемент за класом**  
```javascript
let button = document.querySelector(".btn"); // Перша кнопка з класом "btn"
```


 **Знайти елемент за тегом**  
```javascript
let paragraph = document.querySelector("p"); // Перший <p> на сторінці
```


 **Знайти вкладений елемент**  
```javascript
let link = document.querySelector(".menu a"); // Перше посилання всередині .menu
```


 **Знайти елемент за атрибутом**  
```javascript
let input = document.querySelector("input[type='text']"); // Перше текстове поле
```





### Відмінність від `querySelectorAll()`
- `querySelector()` – повертає тільки один (перший) елемент.  
- `querySelectorAll()` – повертає **всі знайдені елементи у вигляді NodeList.  

🔹 **Приклад `querySelectorAll()`**:  
```javascript
let buttons = document.querySelectorAll(".btn"); // ВСІ кнопки з класом "btn"
```

---
