### Що таке Origin? ###
`Origin` — це заголовок HTTP-запиту, який вказує, з якого джерела (протокол, домен і порт) було зроблено запит. Він використовується браузером для безпеки, особливо у механізмах **CORS (Cross-Origin Resource Sharing)** та **CSRF (Cross-Site Request Forgery)**.  



### **Формат Origin**  
Заголовок `Origin` має такий вигляд:  
```
Origin: https://example.com
```
Він включає:  
- Протокол (scheme): `https://` або `https://`  
- Домен: `example.com`  
- Порт (необов'язковий): `:8080` (якщо використовується нестандартний)  


**Приклад:**  
Якщо вебсайт `https://site.com` відправляє запит на `https://api.site.com`, браузер додає:  
```
Origin: https://site.com
```
Це дозволяє серверу перевірити, чи дозволено обробляти запит.  





### **Як Origin використовується?**  

#### 1️⃣ CORS (Cross-Origin Resource Sharing)  
Сервер може обмежувати запити з інших джерел, встановлюючи заголовок `Access-Control-Allow-Origin`.  

✅ Дозволений запит:
```
Origin: https://trusteddomain.com
Access-Control-Allow-Origin: https://trusteddomain.com
```
🚫 Заборонений запит:  
```
Origin: https://evil.com
Access-Control-Allow-Origin: null
```
Якщо сервер не дозволяє `https://evil.com`, браузер заблокує запит.  


#### 2️⃣ CSRF (Cross-Site Request Forgery) захист
Сайти можуть перевіряти `Origin` для захисту від атак CSRF. Наприклад, сервер може перевіряти, що `Origin` збігається з його доменом перед виконанням дій:  
```python
if request.headers.get("Origin") != "https://secure-site.com":
    return "Forbidden", 403
```
Це запобігає атакам, коли зловмисний сайт змушує браузер користувача робити шкідливі запити.  

#### 3️⃣ WebSockets та безпека
При використанні WebSockets (`wss://` або `ws://`) сервери також можуть перевіряти `Origin` перед встановленням з'єднання.  

### **Висновок**  
`Origin` — це важливий заголовок для веб-безпеки, який дозволяє браузеру і серверам контролювати, звідки надходять запити, і запобігати потенційним атакам.


























### Перевірка origin на сайті ###


### 1. Перевірка через DevTools у браузері
1. DevTools (`F12` або `Ctrl + Shift + I` у Chrome/Firefox).  
2. Вкладка **Network**.  
3. Виконай будь-який запит (наприклад, спробуй авторизацію або відправлення форми).  
4. Натисни на запит у списку та знайди заголовки **Request Headers**.  
5. Якщо є заголовок `Origin`, перевір, як сервер реагує.  
6. У **Response Headers** шукай заголовки `Access-Control-Allow-Origin` або `Vary: Origin`.  


### 2. Перевірка через Burp Suite  
1. Перехопи запит у Burp Suite (Proxy → Intercept).  
2. Відредагуй заголовок `Origin`, вказавши інший домен, наприклад:  
   ```
   Origin: https://evil.com
   ```
3. Відправ запит і перевір відповідь.  
   - Якщо сервер ігнорує зміну або відхиляє запит – перевірка є.  
   - Якщо сервер відповідає так само, як на звичайний запит – перевірки, ймовірно, немає.  


### 3. Перевірка через cURL
Спробуй відправити запит із довільним `Origin`:  
```bash
curl -X POST "https://target.com/api" -H "Origin: https://evil.com" -H "Content-Type: application/json" -d '{"test":"data"}' -v
```
- Якщо у відповіді є `Access-Control-Allow-Origin: https://evil.com`, то перевірки немає.  
- Якщо відповіді немає або є помилка 403 Forbidden, то перевірка є.  


### 4. Перевірка на рівні JavaScript  
Виконай у консолі браузера:  
```javascript
fetch("https://target.com/api", {
  method: "POST",
  headers: { "Origin": "https://evil.com" }
}).then(response => console.log(response))
  .catch(error => console.error(error));
```
Якщо запит заблоковано CORS, сервер перевіряє `Origin`.  

---  
Ці методи допоможуть визначити, чи сайт перевіряє `Origin`, що може бути корисним при пошуку вразливостей, таких як **CSRF** або **CORS misconfiguration**.
