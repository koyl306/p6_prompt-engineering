Надай вхідні дані для аналізу продуктивності.



Потрібно:



```yaml

db\_engine: PostgreSQL 16



table\_schema:

&#x20; users:

&#x20;   columns:

&#x20;     - id bigint pk

&#x20;     - email varchar(255)

&#x20;     - status smallint

&#x20;     - created\_at timestamp

&#x20; orders:

&#x20;   columns:

&#x20;     - id bigint pk

&#x20;     - user\_id bigint fk

&#x20;     - total numeric(12,2)

&#x20;     - status smallint

&#x20;     - created\_at timestamp



existing\_indexes:

&#x20; - CREATE INDEX idx\_orders\_user\_id ON orders(user\_id);

&#x20; - CREATE INDEX idx\_orders\_created\_at ON orders(created\_at);



slow\_query: |

&#x20; SELECT u.id, u.email, SUM(o.total)

&#x20; FROM users u

&#x20; JOIN orders o ON o.user\_id = u.id

&#x20; WHERE o.status = 1

&#x20;   AND o.created\_at >= NOW() - INTERVAL '30 days'

&#x20; GROUP BY u.id, u.email

&#x20; ORDER BY SUM(o.total) DESC

&#x20; LIMIT 100;



explain\_output: |

&#x20; EXPLAIN ANALYZE ...

&#x20; -> Seq Scan on orders ...

&#x20; -> Hash Join ...

&#x20; -> Sort ...



row\_count:

&#x20; users: 10000000

&#x20; orders: 850000000

```



Після цього я:



\* проаналізую execution plan

\* знайду bottlenecks

\* запропоную оптимальні індекси

\* поясню planner behavior

\* дам SQL для index tuning

\* оціню expected speedup

\* запропоную query rewrite та partitioning strategy при потребі



