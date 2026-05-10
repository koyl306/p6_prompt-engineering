\# 1. Schema Design (DB schema prompt)



\## Що добре



\* Чітко задана структура input-параметрів → це сильно підвищує якість відповіді моделі.

\* Є реалістичний production context (SaaS CRM, scale, 15TB).

\* Добре покрито:



&#x20; \* 3NF

&#x20; \* ERD Mermaid

&#x20; \* DDL PostgreSQL

&#x20; \* scaling notes

\* Є прод-розширення (audit, soft-delete, versioning).



\## Що потрібно виправити



\* Перевантажений output scope:



&#x20; \* schema + ERD + DDL + sharding + audit + scaling — це вже \*\*архітектурний дизайн + DBA + SRE в одному\*\*

\* Немає пріоритезації: що must vs optional

\* Multi-tenant strategy не формалізована (shared schema vs row-level isolation не параметризовано чітко)

\* “3NF” може конфліктувати з real-world denormalization (нема дозволу на exceptions)



\## Покращення



\* Розділити output:



&#x20; \* Core schema (must)

&#x20; \* Scalability layer (optional)

\* Додати:



&#x20; \* “denormalization allowed: yes/no”

&#x20; \* “read/write ratio”



\---



\# 2. Query Optimization (Indexes + EXPLAIN)



\## Що добре



\* Дуже сильний реальний кейс:



&#x20; \* 850M rows → production-grade scale

\* Є EXPLAIN ANALYZE → критично правильно

\* Є SQL query з aggregation + ORDER BY

\* Є existing indexes (важливо для reasoning)



\## Що потрібно виправити



\* EXPLAIN output занадто абстрактний:



&#x20; \* "Seq Scan", "Hash Join" без cost metrics → слабка основа для точних рішень

\* Немає:



&#x20; \* selectivity estimates

&#x20; \* cardinality assumptions

\* Query fixed (нема альтернативних query patterns для comparison)



\## Покращення



\* Додати:



&#x20; \* index bloat constraints

&#x20; \* cache hit ratio

&#x20; \* read/write ratio

\* Додати варіант:



&#x20; \* “goal: reduce latency under 200ms”



\---



\# 3. Security (RLS policies)



\## Що добре



\* Дуже сильна модель:



&#x20; \* tenant isolation

&#x20; \* role hierarchy

\* Є:



&#x20; \* inheritance model

&#x20; \* platform\_admin override

\* Є production-level topics:



&#x20; \* SECURITY DEFINER

&#x20; \* BYPASSRLS



\## Що потрібно виправити



\* Access rules описані текстово, але:



&#x20; \* не формалізовані як DSL або schema constraints

\* Немає:



&#x20; \* row ownership model (explicit ownership rules)

\* “manager department logic” не має явної таблиці departments linkage



\## Покращення



\* Додати:



&#x20; \* `tenant\_isolation\_mode: row\_level | schema\_level`

&#x20; \* `auth\_context\_source: JWT / session variable`

\* Додати:



&#x20; \* audit logging requirements



\---



\# 4. Migration (SQL → Prisma)



\## Що добре



\* Дуже правильний enterprise pipeline:



&#x20; \* SQL → Prisma → migration → validation

\* Є:



&#x20; \* unsupported PostgreSQL features list (дуже добре)

\* Є rollback notes + workflow



\## Що потрібно виправити



\* Chain-of-thought вимога “думай покроково” → зайва (не завжди гарантує кращу якість)

\* Python validation script:



&#x20; \* не визначено що саме валідує (schema diff? migration apply?)



\## Покращення



\* Додати:



&#x20; \* migration safety level (low/medium/high risk)

\* Додати:



&#x20; \* “zero downtime required: true/false”



\---



\# 5. N+1 detection (ORM performance)



\## Що добре



\* Дуже сильний debugging prompt:



&#x20; \* logs + code + relationships

\* Покриває:



&#x20; \* eager loading

&#x20; \* DataLoader

&#x20; \* batch loading

\* Є performance trade-offs (cartesian explosion)



\## Що потрібно виправити



\* Немає baseline метрик:



&#x20; \* latency before/after

&#x20; \* query count threshold

\* “SELECT \*” в logs — добре для прикладу, але не production-realistic



\## Покращення



\* Додати:



&#x20; \* “max acceptable queries per request”

&#x20; \* “target latency SLA”



\---



\# 6. Sharding strategy



\## Що добре



\* Дуже сильний distributed systems prompt:



&#x20; \* CQRS

&#x20; \* consistent hashing

&#x20; \* resharding

\* Є:



&#x20; \* geo + GDPR constraints

\* Є growth modeling (4x/year)



\## Що потрібно виправити



\* Немає:



&#x20; \* cost constraints (infra budget)

\* Query patterns не мають frequency weights

\* Cross-shard JOIN описаний, але без fallback strategy



\## Покращення



\* Додати:



&#x20; \* “hot tenant distribution skew %”

&#x20; \* “allowed consistency model per query type”



\---



\# 7. Soft vs Hard delete



\## Що добре



\* Дуже сильний compliance-driven prompt:



&#x20; \* GDPR + PCI + SOC2

\* Є:



&#x20; \* retention policies per entity type

\* Є:



&#x20; \* MVCC + VACUUM implications (дуже правильно для PostgreSQL)



\## Що потрібно виправити



\* Немає clear decision framework



&#x20; \* коли soft delete = default

\* Archival strategy згадана, але не формалізована



\## Покращення



\* Додати:



&#x20; \* decision matrix (rule-based selection)

\* Додати:



&#x20; \* storage cost model



\---



\# 8. Full-text search



\## Що добре



\* Дуже production-grade:



&#x20; \* tsvector + GIN + ranking

\* Є:



&#x20; \* multilingual support

&#x20; \* hybrid FTS + trigram

\* Є relevance model (weighted ranking)



\## Що потрібно виправити



\* ranking formula не формалізована математично

\* autocomplete strategy описана, але не структурована



\## Покращення



\* Додати:



&#x20; \* scoring function definition

\* Додати:



&#x20; \* query latency target (<100ms)



\---



\# 9. Connection pooling



\## Що добре



\* Дуже сильний infra-level prompt:



&#x20; \* Kubernetes + autoscaling

\* Є:



&#x20; \* PgBouncer config

&#x20; \* saturation prevention

&#x20; \* backpressure

\* Є:



&#x20; \* failure scenarios



\## Що потрібно виправити



\* Немає чіткої формули:



&#x20; \* connections = f(RPS, latency, instances)

\* Pool sizing описано, але не математично



\## Покращення



\* Додати:



&#x20; \* connection budget equation

\* Додати:



&#x20; \* per-pod limits formula



\---



\# 10. Backup \& DR



\## Що добре



\* Найсильніший production prompt із усіх:



&#x20; \* PITR

&#x20; \* WAL archiving

&#x20; \* cross-region DR

\* Є:



&#x20; \* runbook

&#x20; \* failure scenarios

&#x20; \* integrity checks

\* Є automation (Python scripts)



\## Що потрібно виправити



\* Recovery testing frequency не задана

\* RTO/RPO mapping частково описаний, але не формалізований у SLA → system mapping



\## Покращення



\* Додати:



&#x20; \* DR drill schedule (monthly/quarterly)

\* Додати:



&#x20; \* restore time benchmarks per scenario



\---



\# Загальний висновок



\## Сильні сторони всіх промптів



\* Production-grade рівень (реально senior+)

\* Добре покриття:



&#x20; \* PostgreSQL internals

&#x20; \* distributed systems

&#x20; \* security + compliance

&#x20; \* ORM + backend integration

\* Сильні structured inputs (YAML/SQL)



\## Основні проблеми системно



1\. Перевантажений scope (over-engineering)

2\. Немає SLA/цілей продуктивності у більшості промптів

3\. Відсутня формалізація decision rules (if/then logic)

4\. Часто змішуються рівні:



&#x20;  \* schema design + infra + SRE в одному запиті



\---



\## Рекомендація (важлива)



Цю бібліотеку варто розділити на 3 рівні:



\* \*\*Level 1: Schema \& SQL\*\*

\* \*\*Level 2: Query \& Performance\*\*

\* \*\*Level 3: Distributed Systems \& SRE\*\*



Бо зараз це “all-in-one senior architecture generator”, а не чиста бібліотека prompt’ів.

