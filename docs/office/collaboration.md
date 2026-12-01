# Files, office editing and document capture

## Samba file server

Plan share boundaries by role before creating directories. Use authenticated SMB and separate read-only archival media from project shares that need write access. Align Samba permissions with filesystem permissions; do not enable guest access just to get past a client credential issue. For a managed Windows test account, open a read-only file, verify a write is rejected there, then create and remove a test file on its writable share. Use a second identity to confirm isolation. Clear conflicting cached mappings when testing as different accounts, but avoid deleting production mappings during diagnostics.

## Nextcloud and Collabora

The deployment separated the app runtime from durable files and PostgreSQL data; Redis served as cache. Provision persistent storage before first startup and check UID/GID mappings, especially with nested containers. Configure the canonical HTTPS origin and trusted proxy settings before inviting employees. Test upload, download, external sharing policy, and a file restored with its corresponding metadata.

For browser-based document editing, run Collabora as a separately verified service. Restrict allowed document origins. Check discovery through the proxy, TLS trust on both paths, and a real editing session all the way to saved changes. If the editor appears to spin, diagnose the app-to-editor connection, callbacks and proxy/WebSocket behavior before reinstalling. Back up both components' configuration before upgrades and do not promote a version merely because its home page loads.

### Google Workspace sign-in

Use the organization's IdP for staff, with a restricted group or app audience and explicitly authorized redirect URI. Use the stable OIDC subject for identity, not a mutable email address. In the original setup, provider-specific claim handling and identifier mapping were separate failure points. Verify a permitted staff login, a denied out-of-scope identity, a returning login that maps to the same account, and an existing local break-glass administrator. Avoid automatic merges of previously created users just because the email matches. Rotate the secret without exposing it in a shell history or screenshot.

## Paperless-ngx

Declare originals, archive, database, OCR/index data and ingestion/export locations before importing real documents. Start with a test document that contains no sensitive data. Confirm automatic intake, text search, permissions, retention and an export you can open. Add OCR languages your staff actually need and compare recognition on representative scripts. Office file conversion and email ingestion add dependencies and permission concerns: verify them separately. Do not use a shared drop folder as a substitute for a private document review process. Protect originals and the database with a coordinated backup.

## Immich

Document whether a media library is appropriate for your office at all. Persist the originals and database; keep regenerable ML model cache separate. Run onboarding as an administrator, then verify upload, download and processing as a non-admin. Check what happens when the machine-learning tier or hardware acceleration is unavailable. Photo-library backup is not just a copy of thumbnails; verify an original and associated database recovery. Hosting or sign-in choices in this deployment are not a recommendation to expose your own instance publicly.
