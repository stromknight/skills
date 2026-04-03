---
name: smartcp-flyway-migration
description: Enforce SmartCP database change delivery via Flyway migrations. Use when requests involve new tables, column changes, index/constraint updates, SQL DDL, data patching, or any backend change that affects DB schema/fields. Apply this skill before implementing related mapper/domain/service changes so all DB changes are delivered as migration scripts, not manual remote SQL.
---

# SmartCP Flyway Migration

Apply this workflow whenever DB-related work appears in SmartCP.

## Required Paths

- Migration directory: `server/jx-chronic-service/jx-chronic-admin/src/main/resources/db/migration/`
- Migration generator: `scripts/new-flyway-migration.sh`
- DB gate: `scripts/ai-quality-gate.sh --mode db`
- Backend startup: `scripts/dev-backend.sh`

## Decision Rule

Treat as migration-required when the request includes any of:

- New table
- Add/modify/drop column
- Index/constraint change
- SQL DDL change
- Data patch tied to schema evolution
- Java domain/mapper changes that imply schema change

Do not skip migration just because someone can run SQL manually on a remote DB.

## Mandatory Workflow

1. Create migration script first.
```bash
bash scripts/new-flyway-migration.sh <description>
```

2. Implement forward-only SQL in the new file:
- `V<version>__<description>.sql` for schema change
- `R__<description>.sql` only for repeatable data fix

3. Implement matching code changes:
- `domain` / `mapper` / `mapper.xml` / `service`
- Keep controller thin; no SQL in controller/service

4. Validate:
```bash
bash scripts/ai-quality-gate.sh --mode db
```
Then run backend compile when required:
```bash
mvn -f server/jx-chronic-service/pom.xml -pl jx-chronic-admin -am -DskipTests compile
```

5. Report migration in delivery:
- Migration file name (for example `V12__add_xxx.sql`)
- Compatibility impact
- Any data backfill behavior

## Hard Constraints

- Do not edit historical `V*.sql` that are already merged/executed.
- Do not deliver schema changes without a Flyway script.
- Do not rely on one-off remote DDL as final delivery path.
- If emergency manual SQL was used, add equivalent Flyway migration in the same task.

## Minimal Example

If adding `patient_archive.extra_code`:

1. Run:
```bash
bash scripts/new-flyway-migration.sh add_patient_archive_extra_code
```
2. Put DDL into generated `V*__add_patient_archive_extra_code.sql`.
3. Update entity/mapper/xml.
4. Run `bash scripts/ai-quality-gate.sh --mode db`.
