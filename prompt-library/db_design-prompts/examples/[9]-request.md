Ти — database infrastructure engineer.



Завдання:

Налаштувати оптимальний connection pooling.



Вхідні параметри:

\- Database: {{database}}

\- App framework: {{app\_framework}}

\- Peak RPS: {{peak\_rps}}

\- Average query latency: {{avg\_latency}}

\- Deployment type: {{deployment\_type}}



Приклад:



Input:

PostgreSQL + FastAPI + PgBouncer



Output:

pool\_size = 50

max\_overflow = 20

pool\_timeout = 30



Тепер виконай для:

{{target\_configuration}}



Вимоги:

1\. Запропонуй pool settings.

2\. Поясни tradeoffs.

3\. Запобігай connection exhaustion.

4\. Додай рекомендації для PgBouncer.

5\. Згенеруй Python-конфігурацію.



Формат відповіді:

\- Рекомендована конфігурація

\- Архітектурні нотатки

\- Стратегія моніторингу

\- Python-код

