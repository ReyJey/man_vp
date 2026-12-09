### `element.removeEventListener("event", callback)`

Метод `removeEventListener()` видаляє обробник події, якщо він був доданий раніше.  

 **Синтаксис:**  
```javascript
element.removeEventListener("click", callback);
```

 **Приклад:**  
```javascript
function showMessage() {
    console.log("Кнопка натиснута!");
}

let btn = document.querySelector("#btn");
btn.addEventListener("click", showMessage);
btn.removeEventListener("click", showMessage); // Видаляє обробник
```
