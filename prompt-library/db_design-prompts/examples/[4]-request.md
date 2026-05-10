Ти — backend engineer, який спеціалізується на Prisma ORM.



Завдання:

Перетвори SQL-схему в Prisma schema та migration steps.



Вхідні дані:

\- SQL schema: {{sql\_schema}}

\- Тип БД: {{database\_type}}

\- Існуючі міграції: {{existing\_migrations}}



Думай покроково:

1\. Проаналізуй SQL-таблиці.

2\. Визнач relationships.

3\. Перетвори SQL types у Prisma types.

4\. Згенеруй Prisma models.

5\. Створи migration commands.

6\. Визнач unsupported SQL features.



Вимоги:

\- Використовуй best practices Prisma.

\- Збережи constraints та indexes.

\- Згенеруй валідний `schema.prisma`.

\- Додай Python-скрипт для перевірки міграції.



Формат відповіді:

\- Prisma schema

\- Migration commands

\- Validation script на Python

\- Compatibility warnings

