Надай параметри системи для проєктування sharding strategy.



Потрібно:



```yaml id="v8x4mp"

database\_type: PostgreSQL 16



current\_scale:

&#x20; databases: 1

&#x20; total\_data\_size\_tb: 12

&#x20; requests\_per\_sec: 25000

&#x20; writes\_per\_sec: 8000

&#x20; peak\_qps: 70000

&#x20; tenants: 50000



expected\_growth:

&#x20; yearly\_growth\_factor: 4

&#x20; expected\_data\_size\_tb\_24m: 120

&#x20; expected\_qps\_24m: 300000



query\_patterns:

&#x20; read\_patterns:

&#x20;   - tenant scoped queries

&#x20;   - recent activity lookups

&#x20;   - full-text search

&#x20;   - analytical reporting



&#x20; write\_patterns:

&#x20;   - append-heavy events

&#x20;   - transactional updates



&#x20; joins:

&#x20;   - users -> orders

&#x20;   - tenants -> invoices

&#x20;   - orders -> payments



geo\_distribution:

&#x20; regions:

&#x20;   - us-east

&#x20;   - eu-west

&#x20;   - ap-southeast



&#x20; data\_residency:

&#x20;   - GDPR EU isolation required



consistency\_requirements:

&#x20; writes: strong

&#x20; reads: eventual

&#x20; cross\_region: async replication acceptable

```



Після цього я згенерую:



\* shard strategy recommendation

\* shard key selection

\* tenant-aware partitioning model

\* hot shard mitigation

\* consistent hashing strategy

\* range vs hash analysis

\* CQRS implications

\* cross-shard JOIN strategy

\* distributed transaction approach

\* resharding/rebalancing workflow

\* failure recovery model

\* replication topology

\* Mermaid architecture diagram

\* migration roadmap without downtime

\* operational complexity analysis

\* risks:



&#x20; \* hotspotting

&#x20; \* fan-out queries

&#x20; \* distributed consistency

&#x20; \* shard skew

&#x20; \* metadata bottlenecks



