### `document.querySelectorAll()` ###

`document.querySelectorAll()` – це метод для **пошуку всіх** HTML-елементів, які відповідають CSS-селектору.  

---

### Синтаксис:
```javascript
let elements = document.querySelectorAll("селектор");
```
- `селектор` – будь-який CSS-селектор (`#id`, `.class`, `tag`, `[attr]`, тощо).  
- Повертає `NodeList` (список всіх знайдених елементів).  
- Якщо елементи не знайдені, повертає порожній `NodeList`.  

---

### Приклади використання:  

 **Знайти всі елементи з класом**  
```javascript
let buttons = document.querySelectorAll(".btn"); // ВСІ кнопки з класом "btn"
```

 **Знайти всі параграфи (`<p>`)**  
```javascript
let paragraphs = document.querySelectorAll("p"); // ВСІ <p> на сторінці
```

 **Знайти всі посилання всередині `.menu`**  
```javascript
let links = document.querySelectorAll(".menu a"); // ВСІ <a> в .menu
```

 **Знайти всі чекбокси**  
```javascript
let checkboxes = document.querySelectorAll("input[type='checkbox']");
```

---

### Як працювати з `NodeList`?

Так як `querySelectorAll()` повертає `NodeList` (подібний до масиву), можна перебрати його:

🔹 **Цикл `forEach()`**  
```javascript
document.querySelectorAll(".btn").forEach(button => {
    console.log("Кнопка:", button.textContent);
});
```

🔹 **Перетворення у масив (`Array.from()`)**  
```javascript
let buttonsArray = Array.from(document.querySelectorAll(".btn"));
```

---



### Відмінність від `querySelector()`
- `querySelector()` – повертає тільки один (перший) елемент.  
- `querySelectorAll()` – повертає всі знайдені елементи.  

🔹 **Приклад:**  
```javascript
let firstButton = document.querySelector(".btn");      // Поверне 1 кнопку
let allButtons = document.querySelectorAll(".btn");    // Поверне всі кнопки
```

---
