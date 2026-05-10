# 1. Schema Design (DB schema prompt)

## Що добре

* Чітко задана структура input-параметрів → це сильно підвищує якість відповіді моделі.
* Є реалістичний production context (SaaS CRM, scale, 15TB).
* Добре покрито:

  * 3NF
  * ERD Mermaid
  * DDL PostgreSQL
  * scaling notes
* Є прод-розширення (audit, soft-delete, versioning).

## Що потрібно виправити

* Перевантажений output scope:

  * schema + ERD + DDL + sharding + audit + scaling — це вже **архітектурний дизайн + DBA + SRE в одному**
* Немає пріоритезації: що must vs optional
* Multi-tenant strategy не формалізована (shared schema vs row-level isolation не параметризовано чітко)
* “3NF” може конфліктувати з real-world denormalization (нема дозволу на exceptions)

## Покращення

* Розділити output:

  * Core schema (must)
  * Scalability layer (optional)
* Додати:

  * “denormalization allowed: yes/no”
  * “read/write ratio”

---

# 2. Query Optimization (Indexes + EXPLAIN)

## Що добре

* Дуже сильний реальний кейс:

  * 850M rows → production-grade scale
* Є EXPLAIN ANALYZE → критично правильно
* Є SQL query з aggregation + ORDER BY
* Є existing indexes (важливо для reasoning)

## Що потрібно виправити

* EXPLAIN output занадто абстрактний:

  * "Seq Scan", "Hash Join" без cost metrics → слабка основа для точних рішень
* Немає:

  * selectivity estimates
  * cardinality assumptions
* Query fixed (нема альтернативних query patterns для comparison)

## Покращення

* Додати:

  * index bloat constraints
  * cache hit ratio
  * read/write ratio
* Додати варіант:

  * “goal: reduce latency under 200ms”

---

# 3. Security (RLS policies)

## Що добре

* Дуже сильна модель:

  * tenant isolation
  * role hierarchy
* Є:

  * inheritance model
  * platform_admin override
* Є production-level topics:

  * SECURITY DEFINER
  * BYPASSRLS

## Що потрібно виправити

* Access rules описані текстово, але:

  * не формалізовані як DSL або schema constraints
* Немає:

  * row ownership model (explicit ownership rules)
* “manager department logic” не має явної таблиці departments linkage

## Покращення

* Додати:

  * `tenant_isolation_mode: row_level | schema_level`
  * `auth_context_source: JWT / session variable`
* Додати:

  * audit logging requirements

---

# 4. Migration (SQL → Prisma)

## Що добре

* Дуже правильний enterprise pipeline:

  * SQL → Prisma → migration → validation
* Є:

  * unsupported PostgreSQL features list (дуже добре)
* Є rollback notes + workflow

## Що потрібно виправити

* Chain-of-thought вимога “думай покроково” → зайва (не завжди гарантує кращу якість)
* Python validation script:

  * не визначено що саме валідує (schema diff? migration apply?)

## Покращення

* Додати:

  * migration safety level (low/medium/high risk)
* Додати:

  * “zero downtime required: true/false”

---

# 5. N+1 detection (ORM performance)

## Що добре

* Дуже сильний debugging prompt:

  * logs + code + relationships
* Покриває:

  * eager loading
  * DataLoader
  * batch loading
* Є performance trade-offs (cartesian explosion)

## Що потрібно виправити

* Немає baseline метрик:

  * latency before/after
  * query count threshold
* “SELECT *” в logs — добре для прикладу, але не production-realistic

## Покращення

* Додати:

  * “max acceptable queries per request”
  * “target latency SLA”

---

# 6. Sharding strategy

## Що добре

* Дуже сильний distributed systems prompt:

  * CQRS
  * consistent hashing
  * resharding
* Є:

  * geo + GDPR constraints
* Є growth modeling (4x/year)

## Що потрібно виправити

* Немає:

  * cost constraints (infra budget)
* Query patterns не мають frequency weights
* Cross-shard JOIN описаний, але без fallback strategy

## Покращення

* Додати:

  * “hot tenant distribution skew %”
  * “allowed consistency model per query type”

---

# 7. Soft vs Hard delete

## Що добре

* Дуже сильний compliance-driven prompt:

  * GDPR + PCI + SOC2
* Є:

  * retention policies per entity type
* Є:

  * MVCC + VACUUM implications (дуже правильно для PostgreSQL)

## Що потрібно виправити

* Немає clear decision framework

  * коли soft delete = default
* Archival strategy згадана, але не формалізована

## Покращення

* Додати:

  * decision matrix (rule-based selection)
* Додати:

  * storage cost model

---

# 8. Full-text search

## Що добре

* Дуже production-grade:

  * tsvector + GIN + ranking
* Є:

  * multilingual support
  * hybrid FTS + trigram
* Є relevance model (weighted ranking)

## Що потрібно виправити

* ranking formula не формалізована математично
* autocomplete strategy описана, але не структурована

## Покращення

* Додати:

  * scoring function definition
* Додати:

  * query latency target (<100ms)

---

# 9. Connection pooling

## Що добре

* Дуже сильний infra-level prompt:

  * Kubernetes + autoscaling
* Є:

  * PgBouncer config
  * saturation prevention
  * backpressure
* Є:

  * failure scenarios

## Що потрібно виправити

* Немає чіткої формули:

  * connections = f(RPS, latency, instances)
* Pool sizing описано, але не математично

## Покращення

* Додати:

  * connection budget equation
* Додати:

  * per-pod limits formula

---

# 10. Backup & DR

## Що добре

* Найсильніший production prompt із усіх:

  * PITR
  * WAL archiving
  * cross-region DR
* Є:

  * runbook
  * failure scenarios
  * integrity checks
* Є automation (Python scripts)

## Що потрібно виправити

* Recovery testing frequency не задана
* RTO/RPO mapping частково описаний, але не формалізований у SLA → system mapping

## Покращення

* Додати:

  * DR drill schedule (monthly/quarterly)
* Додати:

  * restore time benchmarks per scenario

---

# Загальний висновок

## Сильні сторони всіх промптів

* Production-grade рівень (реально senior+)
* Добре покриття:

  * PostgreSQL internals
  * distributed systems
  * security + compliance
  * ORM + backend integration
* Сильні structured inputs (YAML/SQL)

## Основні проблеми системно

1. Перевантажений scope (over-engineering)
2. Немає SLA/цілей продуктивності у більшості промптів
3. Відсутня формалізація decision rules (if/then logic)
4. Часто змішуються рівні:

   * schema design + infra + SRE в одному запиті

---

## Рекомендація (важлива)

Цю бібліотеку варто розділити на 3 рівні:

* **Level 1: Schema & SQL**
* **Level 2: Query & Performance**
* **Level 3: Distributed Systems & SRE**

Бо зараз це “all-in-one senior architecture generator”, а не чиста бібліотека prompt’ів.
