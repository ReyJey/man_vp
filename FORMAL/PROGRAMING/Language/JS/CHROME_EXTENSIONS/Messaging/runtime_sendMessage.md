### `chrome.runtime.sendMessage()` ###

Метод `chrome.runtime.sendMessage()` використовується для відправки повідомлення від `content.js` або `popup.js` до `background.js`.  
---


### ** Синтаксис: **  
```javascript
chrome.runtime.sendMessage(дані, callback);
```
- **`дані`** – інформація, яку ми передаємо (може бути об'єкт, рядок тощо).  
- **`callback`** (необов’язковий) – функція, яка отримає відповідь від `background.js`.  
---


### ** Приклад використання: **  
✅ Відправка повідомлення з `content.js` у `background.js`  
```javascript
chrome.runtime.sendMessage({ action: "hello" });
```

✅ З відповіддю
```javascript
chrome.runtime.sendMessage({ action: "getData" }, (response) => {
    console.log("Отримано відповідь:", response);
});
```
---
