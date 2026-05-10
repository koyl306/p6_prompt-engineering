Щоб спроєктувати коректну схему, потрібні конкретні значення для параметрів.



Надай:



\* Бізнес-домен

\* Очікуване навантаження (наприклад: 10k users / 1M tx per day)

\* Основні сутності

\* Зв’язки між сутностями

\* Вимоги комплаєнсу (GDPR, HIPAA, PCI DSS тощо)

\* Тип БД (PostgreSQL, Aurora PostgreSQL, CockroachDB тощо)

\* Чи потрібен multi-tenant (shared schema / separate schema / separate DB)



Приклад:



```yaml

business\_domain: SaaS CRM platform

expected\_scale:

&#x20; users: 5M

&#x20; requests\_per\_sec: 20k

&#x20; data\_volume: 15TB



main\_entities:

&#x20; - users

&#x20; - organizations

&#x20; - contacts

&#x20; - deals

&#x20; - activities



relationships:

&#x20; - organization has many users

&#x20; - organization has many contacts

&#x20; - contact belongs to organization

&#x20; - deal belongs to contact

&#x20; - activity polymorphic relation to deal/contact



compliance\_requirements:

&#x20; - GDPR

&#x20; - SOC2



database\_type: PostgreSQL 16



multi\_tenant:

&#x20; strategy: shared\_schema

```



Після цього згенерую:



\* 3NF схему

\* ERD Mermaid

\* Production-grade PostgreSQL DDL

\* Індекси

\* Partitioning/sharding рекомендації

\* Multi-tenant strategy

\* Audit/soft-delete/versioning підхід

\* Scaling notes для high-load systems



