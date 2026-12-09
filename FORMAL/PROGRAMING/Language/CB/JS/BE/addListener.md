### **Lifecycle Events → `chrome.runtime.onInstalled.addListener`**  
**Опис:** Виконується при встановленні або оновленні розширення.  

```javascript
chrome.runtime.onInstalled.addListener(({ reason }) => {
    if (reason === "install") {
        console.log("Extension installed");
    } else if (reason === "update") {
        console.log("Extension updated");
    }
});
```

**Приклад використання:**  
- Показати вітальне повідомлення при першому встановленні.  
- Виконати міграцію даних при оновленні.
