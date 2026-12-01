# Backups, storage and updates

## Three distinct recovery layers

1. **Guest archives:** schedule Proxmox VM/container backups to a destination separate from the primary data pool. Establish retention and verify that the actual archive mount is present before writing. Confirm which bind mounts, passed-through devices and external volumes are not captured by a guest archive.
2. **Service data:** use ZFS snapshots for convenient recovery and take an independent local copy where appropriate. Persistent volumes and databases need coordinated point-in-time recovery; a filesystem snapshot is not automatically an application-consistent database backup. Confirm that encryption is enabled where expected and that operators can recover keys outside the pool.
3. **Offsite:** encrypt before upload with Restic and scope the backup identity to its intended storage. The original used a separate Drive backup path for encrypted artifacts. Verify the identity can list the intended repository without reaching unrelated files. Don't treat a tray icon or OAuth login as proof new snapshots exist; check the timestamp, the last job outcome and a restore.

## Test recovery before the incident

Keep a private register of host rebuild prerequisites, unlock materials, guest archives and app configuration. Restore a file and compare its hash to the original. Then restore a guest without the production network attached, verify it boots and test its application with synthetic data. An isolated boot avoids duplicate MAC/IP and accidental outbound jobs. Record what was not restored and how long recovery took. See the [actual recovery case](../recovery.md).

If backup OAuth credentials are revoked or no longer refresh, distinguish the local connector sign-in from scope, consent-app state and provider authorization. Repair via the official provider flow; verify that historical encrypted snapshots still open and that the next scheduled backup is fresh. Keep older credentials only as long as an approved rollback requires.

## Updating containers

Group services by risk, not by whether a new tag exists. Use controlled updates for databases, stateful applications and anything with an explicit upgrade sequence. A historical automatic update list was not an assurance that every service was safe to update unattended. Prefer pinned reviewed versions and a recovery copy; inspect logs, check dependencies and run an application-level smoke test after each update. Keep the previous image until acceptance, but don't assume it can restore a migrated database.

Stirling-PDF was an early deployment and was later retired. Do not use the old install as a recommendation to expose a document converter without authentication. If introducing one, use synthetic files for acceptance, restrict uploads and check how temporary files are retained. Remove old proxy entries and monitoring targets when retiring a service.
