### **`document.body.insertAdjacentHTML`**  

Метод `insertAdjacentHTML` додає HTML-код у вказане місце відносно елемента, не перезаписуючи його вміст (на відміну від `innerHTML`).  

---

### **Синтаксис**  
```javascript
element.insertAdjacentHTML(position, htmlString);
```
  **`position`** – місце вставки:  
  - `"beforebegin"` → перед елементом  
  - `"afterbegin"` → всередині елемента на початку  
  - `"beforeend"` → всередині елемента в кінці  
  - `"afterend"` → після елемента  
  **`htmlString`** – рядок із HTML-кодом.  

---

### **Приклад використання**  
✅ **Додає новий блок у `body`**  
```javascript
document.body.insertAdjacentHTML("beforeend", "<div>Привіт, світ!</div>");
```

✅ **Створює плаваюче сповіщення**  
```javascript
document.body.insertAdjacentHTML("beforeend", `
    <div style="position: fixed; bottom: 10px; right: 10px; background: yellow; padding: 5px;">
        Сповіщення!
    </div>
`);
```

---
