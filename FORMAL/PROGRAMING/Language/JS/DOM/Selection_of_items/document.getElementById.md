
```
document.getElementById("id") - отримує елемент за його id.  
Повертає об'єкт або null, якщо елемента немає.
```





### **Що таке `document.getElementById` в JavaScript?**  
`document.getElementById` — це метод об'єкта `document` в JavaScript, який використовується для отримання елемента HTML за його **унікальним** `id`.


### **Як працює?**  
Він повертає **посилання на елемент** або `null`, якщо елемента з таким `id` немає в документі.


### **Синтаксис:**  
```javascript
let element = document.getElementById("someId");
```
- `"someId"` — це значення атрибута `id` у HTML.
- `element` — змінна, в яку буде збережений об'єкт DOM (якщо елемент знайдено).


### **Приклад використання:**
```html
<button id="myButton">Натисни мене</button>
```


```javascript
let button = document.getElementById("myButton");
button.addEventListener("click", () => {
    alert("Кнопку натиснуто!");
});
```

**Що відбувається?**  
- `document.getElementById("myButton")` знаходить кнопку `<button>` за `id="myButton"`.
- `addEventListener("click", ...)` додає обробник події, який викличе `alert`, коли кнопку натиснуть.


### **Що повертає `document.getElementById`?**
1. **Об'єкт DOM**, якщо елемент знайдено.
2. **`null`**, якщо елемента з таким `id` не існує.


#### **Приклад, коли `null`:**  
```javascript
let elem = document.getElementById("nonExistent");
console.log(elem); // Виведе: null
```

### **Обмеження:**
- `id` **має бути унікальним** на сторінці. Якщо кілька елементів мають однаковий `id`, метод поверне **тільки перший** знайдений елемент.

---






### **ПРАКТИКА ВИКОРИСТАННЯ**
- Фоновий скрипт виконується при встановленні розширення


### (Фоновий скрипт виконується при встановленні розширення.) ###
*****************************************************************
```javascript
chrome.runtime.onInstalled.addListener(() => {
    console.log("NoteMaster installed!");
});
```
  **Що робить:**
- Виводить у консоль повідомлення про встановлення.
- Може бути розширений для ініціалізації налаштувань за замовчуванням.
