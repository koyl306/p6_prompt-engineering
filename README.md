# PostgreSQL Backup & Disaster Recovery Toolkit

## 📌 Огляд

`db_design_prompts.py` — це одновфайлова утиліта для базового управління backup та disaster recovery PostgreSQL бази даних.

Інструмент реалізує ключові операції життєвого циклу даних:

- Full backup (pg_dump)
- Restore (pg_restore)
- WAL archiving (для PITR-ready архітектури)
- Перевірка доступності БД
- Валідація backup-файлів

Рішення орієнтоване на:
- production MVP
- small/medium scale системи
- Kubernetes або VM-based інфраструктуру
- S3-compatible storage

---

## 🏗 Архітектура

Система базується на трьох ключових компонентах:

1. **Full backups**
   - періодичний snapshot всієї БД
   - використовується як baseline для recovery

2. **WAL archiving**
   - інкрементальні журнали змін
   - дозволяють point-in-time recovery (PITR)

3. **Restore pipeline**
   - відновлення з backup + WAL replay

---

## ⚙️ Встановлення

### Вимоги
- Python 3.9+
- PostgreSQL client tools (`pg_dump`, `pg_restore`, `pg_isready`)
- AWS CLI (для S3 storage)

### Налаштування змінних середовища

```bash
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432
export POSTGRES_DB=app_db
export POSTGRES_USER=postgres
export BACKUP_BUCKET=s3://pg-backups
````

---

## 🚀 Використання

### 🔹 Створення backup

```bash
python db_design_prompts.py backup
```

📌 Результат:

* створюється compressed backup
* завантажується в S3 bucket

---

### 🔹 Відновлення бази

```bash
python db_design_prompts.py restore /path/to/backup.dump
```

📌 Використовується:

* `pg_restore`
* очищення перед відновленням (`-c` flag)

---

### 🔹 Архівація WAL

```bash
python db_design_prompts.py wal /var/lib/postgresql/wal/file
```

📌 Викликається автоматично через:

```sql
archive_command
```

---

### 🔹 Перевірка стану БД

```bash
python db_design_prompts.py check
```

---

## 🧠 Висновки

Цей інструмент є **мінімалістичним DR framework**, який покриває базові вимоги production backup стратегії PostgreSQL.

* WAL archiving є критичним для будь-якої production системи
* pg_dump підходить лише як baseline backup механізм
* PITR можливий лише при правильному поєднанні full backup + WAL chain
* S3 storage забезпечує необхідну durability без ускладнення інфраструктури
