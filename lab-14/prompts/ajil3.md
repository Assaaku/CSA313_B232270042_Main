# Ажил 3 — Locator self-healing
AI: ChatGPT (GPT-6.2)
Огноо: 2026-12-18

## Prompt
demo-v2.html-ийн DOM-ыг ашиглан эвдэрсэн #loginBtn локаторыг солих локатор санал болго. Итгэлцлийн үндэслэлийг тайлбарла.
```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

## AI output
form.auth-form button[type='submit']
Шинэ DOM-д auth-form доторх submit товч нь Нэвтрэх гэсэн бичвэртэй. ID арилсан боловч товчны үүрэг хадгалагдсан.
Итгэлцлийг toHaveCount(1) болон toHaveText ашиглан шалгана.
Семантик хувилбар: getByRole('button', { name: 'Нэвтрэх', exact: true }).
