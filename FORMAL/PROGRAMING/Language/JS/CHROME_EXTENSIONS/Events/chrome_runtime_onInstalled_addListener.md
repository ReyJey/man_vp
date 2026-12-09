### **`chrome.runtime.onInstalled.addListener`**  


`chrome.runtime.onInstalled.addListener` — це метод **Chrome Extensions API**, який виконує код під час **встановлення або оновлення розширення**.  

  **Використовуються**  
- Для ініціалізації налаштувань після встановлення.  
- Для міграції даних при оновленні розширення.  
- Для відображення повідомлення про зміни після оновлення.  

  **Приклад використання:**  
```javascript
chrome.runtime.onInstalled.addListener((details) => {
    if (details.reason === "install") {
        console.log("Розширення встановлено вперше!");
    } else if (details.reason === "update") {
        console.log("Розширення оновлено!");
    }
});
```
  **Доступні значення `details.reason`:**  
- `"install"` — якщо розширення встановлено вперше.  
- `"update"` — якщо розширення оновилося.  
- `"chrome_update"` — якщо оновився Chrome.  

  **Де використовувати?**  
Цей код зазвичай додають у `background.js` або `service_worker.js` у розширенні Chrome. 🚀
