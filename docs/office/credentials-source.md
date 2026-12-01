# Credentials and source control

## Vaultwarden

Create data storage before first use. Protect the web service behind TLS and your access policy; tightly restrict the administrative surface and close unrestricted registration once intended accounts exist. Plan separate access for administrators and employees, test browser and mobile sign-in, and verify that normal users cannot reach admin features. If using SMTP or multi-factor authentication, test delivery and account recovery with a non-admin account. A vault is a high-value dependency: operators need a separately recoverable way to unlock the storage that holds it. Back up the supported database and attachments, and test an isolated restore. Do not place the recovery instructions solely inside the vault.

## Forgejo

Use durable storage for repository objects, LFS data and application configuration, plus the database for account, issue and pull request state. Set a private default visibility and disable open registration for an office instance. Verify an invited user can clone/push a disposable repository, an unauthorized user cannot see it, and any proxy exposes only intended entry points. Published portfolio docs should start in a new repository rather than flipping a production repo public.

### Upgrade and rollback

The original upgrade used a clean stop, application and database backup, then a tested application start and real Git operation. Capture repository and DB state together. Read release notes for required intermediate upgrades and data migrations; an old image tag alone is not a rollback if the database schema changed. Keep previous images until acceptance. Verify version, application health, authorizations and a disposable clone/push. If reverting after a schema change, restore matching app and database state instead of pointing the older binary at the newer database.
