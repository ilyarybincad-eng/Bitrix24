# Цепочка холодного аутрича — лиды (внедрено в Bitrix24)

Портал `b24-nztncq.bitrix24.com` · CRM → Лиды → Automation rules.
Ниша: рефрижератор для produce & floral, cross-border US↔Canada.
Принцип: релевантность → ценность → доверие → breakup. Подпись сохранена.

## Реализованные письма (робот «Send email» на стадии)

| Стадия | Задержка | Тема | Суть |
|---|---|---|---|
| Intro leads | 0 дн | reefer capacity on your lanes? | Зацепка: свои reefer-фуры, вопрос про надёжность лейнов |
| First email | 3 дн | re: reefer capacity for your lanes | Ценность: asset-based, бенчмарк ставки |
| Follow up | 4 дн | keeping floral cold across the border | Доверие: труск, который доедет + чистая граница |
| MailBlast | 7 дн | closing your file | Breakup: «reply trucks» когда пойдёт пик |

Все письма: «Hi there,» (без сломанных плейсхолдеров), click-tracking включён, подпись Ilya Rybin / Account Executive / TEL (647) 930-1755 / ilya.r@xansystems.com.

## Touch 4 и Touch 5 (добавлены новыми роботами в Follow up)

| Робот | Задержка | Тема | Суть |
|---|---|---|---|
| Send email #2 (Follow up) | 5 дн | a firm rate for your lanes? | Прямое предложение: лейн + объём → ставка за 24ч |
| Send email #3 (Follow up) | 6 дн (после предыдущего) | are you the right person? | Лёгкий пинг: тот ли это контакт |

Отправитель — ilya.r@xansystems.com, текстовая подпись, click-tracking вкл.
Итог: Follow up = 3 письма подряд (4д → +5д → +6д). На Need Review письма по-прежнему нет (там Create task + Notification).

## Открытые вопросы
- В старых шаблонах был плейсхолдер `Hi {{Name}},` / `{Lead Name}` — проверить, не уходил ли он клиентам как буквальный текст.
- Доступ к bizproc через API закрыт (нужен админ) — Workflow-роботы на «Opened but not respond» и «Current customers» не проверены.
