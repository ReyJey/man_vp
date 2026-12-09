### `chrome.runtime.onMessage.addListener()` – слухає повідомлення ###

Метод `chrome.runtime.onMessage.addListener()` використовується в `background.js` або `content.js` для отримання повідомлень, які були надіслані через `chrome.runtime.sendMessage()`.  
---


### ** Синтаксис: **  
```javascript
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    // Код, який виконується при отриманні повідомлення
});
```
- `message` – дані, які були надіслані.  
- `sender` – інформація про відправника (можна перевірити, звідки прийшло повідомлення).  
- `sendResponse` – функція для відповіді відправнику.  
---


### ** Приклад використання: **  
✅ Обробка повідомлення в `background.js`
```javascript
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.action === "getData") {
        sendResponse({ data: "Ось ваші дані!" });
    }
});
```
 **Що тут відбувається?**  
- Коли приходить повідомлення, перевіряємо його `action`.  
- Якщо це `"getData"`, повертаємо відповідь через `sendResponse()`.  

✅ Відправка повідомлення з `content.js`
```javascript
chrome.runtime.sendMessage({ action: "getData" }, (response) => {
    console.log("Отримано відповідь:", response.data);
});
```
---


### ** Де це використовувати? **  
- Для комунікації між **popup.js → background.js**  
- Для передачі даних від **content.js → background.js**  
- Для взаємодії між частинами розширення  
