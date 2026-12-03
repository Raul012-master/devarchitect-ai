# Deployment and Data Rollback

## Separate rollback domains

Never treat "rollback" as one operation. Assess these domains independently:

1. **Application artifact rollback:** restore the previous immutable build, image, release directory, or deployment revision.
2. **Configuration rollback:** restore compatible environment/configuration values without exposing secrets.
3. **Schema migration rollback:** reverse or forward-fix database schema changes only when the migration is explicitly designed and verified as safe.
4. **Data recovery:** restore or reconstruct data from a verified backup, point-in-time recovery, or a documented compensating operation.

Rolling back application code does not automatically roll back schema changes or restore deleted/modified data.

## Expand-and-contract preference

For changes that must support old and new application versions:

1. Expand: add backward-compatible schema elements.
2. Deploy code that can work with both old and new representations.
3. Backfill or migrate data in a controlled, observable way.
4. Switch reads/writes after validation.
5. Contract: remove obsolete schema only in a later, separately approved change.

Do not promise that a migration is reversible merely because a down-migration exists. Review whether it loses data, whether it is safe under concurrent traffic, and whether the old application version remains compatible.

## Production deployment gates

Before a production change, verify and record:
- Target environment and application/service identity.
- Current deployed version and a known-good rollback target.
- Backup existence, age, scope, and restore-test status when data is at risk.
- Migration plan, expected lock/downtime, compatibility, and recovery strategy.
- Health checks, smoke tests, monitoring, and rollback trigger thresholds.
- Explicit user authorization for the production operation and any destructive step.

Use staged/canary/blue-green deployment where supported. Keep the previous artifact available until the new release is stable and the retention/cleanup action is separately authorized.

## Approval boundaries

Preparation, review, and a proposed deployment plan are not deployment authorization. Production writes, traffic switching, destructive migrations, data restoration, and deletion of old releases require explicit approval describing the target and action. If the target or consequences are ambiguous, stop and clarify.

## Report rollback capability precisely

For each domain, label rollback as:
- Verified and available.
- Designed but not tested.
- Not available.
- Requires backup/restore or manual recovery.

Never claim a database rollback is safe without evidence. Prefer forward-fix or restore strategies when reversing a migration would cause data loss.
