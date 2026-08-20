<!--
TEMPLATE CONTRACT
Target: /docs/OPERATIONS.md
Activation: create only when recurring operational runbooks/observability/recovery knowledge is genuinely required.
Mode: create-or-update
Responsibility: keeping a live system diagnosable and recoverable.
Sources: actual monitoring/logging tools, worker/job configuration, provider backup settings, incident learnings.
Rules:
- Do not invent SLOs, alert thresholds, backups, RPO/RTO, dashboards, queues, or runbooks.
- Remove any section not backed by the current system.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Operations

> {{ONE_LINE_OPERATIONS_PURPOSE}}

## Service health

| Signal | Check | Expected result |
| --- | --- | --- |
| {{SIGNAL}} | `{{VERIFIED_CHECK}}` | {{EXPECTED_RESULT}} |

<!-- OPTIONAL -->
## Logs and observability

{{VERIFIED_LOG_FORMAT, LOCATION, SEARCH/INSPECTION_WORKFLOW, AND_SENSITIVE_DATA_RULES}}

<!-- OPTIONAL -->
## Background jobs / workers

| Process | Responsibility | Failure / retry behavior |
| --- | --- | --- |
| {{PROCESS}} | {{RESPONSIBILITY}} | {{VERIFIED_BEHAVIOR}} |

<!-- OPTIONAL: Repeat for real recurring incidents only. -->
## Runbooks

### {{INCIDENT_OR_OPERATION}}

**Symptoms**

- {{VERIFIED_SYMPTOM}}

**Diagnosis**

```bash
{{VERIFIED_DIAGNOSTIC_STEP}}
```

**Action**

1. {{ACTION}}
2. {{ACTION}}

<!-- OPTIONAL: Include only when backup/recovery mechanism is known and tested/documented. -->
## Backups and recovery

- **Protected data:** {{DATA}}
- **Backup mechanism:** {{VERIFIED_MECHANISM}}
- **Restore procedure:** {{VERIFIED_PROCEDURE_OR_PROVIDER_WORKFLOW}}

<!-- OPTIONAL -->
## Maintenance

- {{REAL_RECURRING_MAINTENANCE_TASK}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
