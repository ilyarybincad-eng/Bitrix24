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

## Не реализовано (нужно добавлять новых роботов)
- Touch 4 (день 12, прямое предложение «firm rate за 24ч») и Touch 5 (день 18, «right person?») — для них нужно ДОБАВИТЬ ещё 2 робота «Send email» на стадию Follow up. На Need Review письма нет вовсе.

## Открытые вопросы
- В старых шаблонах был плейсхолдер `Hi {{Name}},` / `{Lead Name}` — проверить, не уходил ли он клиентам как буквальный текст.
- Доступ к bizproc через API закрыт (нужен админ) — Workflow-роботы на «Opened but not respond» и «Current customers» не проверены.
