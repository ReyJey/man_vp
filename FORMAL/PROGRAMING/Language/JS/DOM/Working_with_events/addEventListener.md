### `element.addEventListener(event, callback, options)` ###

Метод `addEventListener()` додає обробник події до елемента.
Метод дозволяє сказати елементу: "Коли станеться певна подія – зроби щось!"

  **Синтаксис:**  
```javascript
element.addEventListener(event, callback, options);
```
- `event` – назва події (`"click"`, `"mouseover"`, `"keydown"`, тощо).  
- `callback` – функція, що виконається при події.  
- `options`(необов’язково) – додаткові параметри.  


  **Приклад:**  
```javascript
document.getElementById("btn").addEventListener("click", () => {
    console.log("Кнопку натиснуто!");
}, { once: true });
```
✅ Подія `"click"` спрацює лише один раз завдяки `{ once: true }`.  


```javascript
let button = document.querySelector("button");

button.addEventListener("click", () => {
    alert("Ти натиснув кнопку!");
});
```

```javascript
let text = document.querySelector("p");

text.addEventListener("mouseover", () => {
    text.style.color = "red"; // Змінює колір тексту
});
```

---


###  Додаткові параметри (`options`)
- `once: true` – обробник виконається лише один раз.  
- `passive: true` – підвищує продуктивність для подій скролу.  
- `capture: true` – змінює фазу обробки події (захоплення vs. спливання).  

---

### Приклади використання

 **Звичайний обробник кліку:**  
```javascript
document.querySelector("#box").addEventListener("click", () => {
    console.log("Блок натиснуто!");
});
```

 **Обробник для кількох елементів:**  
```javascript
document.querySelectorAll(".btn").forEach(button => {
    button.addEventListener("click", () => {
        console.log("Натиснуто кнопку:", button.textContent);
    });
});
```

 **Подія, що виконується один раз:**  
```javascript
document.getElementById("myButton").addEventListener("click", () => {
    console.log("Ця подія спрацює лише раз!");
}, { once: true });
```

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
