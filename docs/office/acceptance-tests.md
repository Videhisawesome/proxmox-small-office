# Pilot acceptance tests

Run these against an isolated pilot with disposable accounts and files, not by intentionally breaking a live office. The variable names below are placeholders; set them for your own pilot. Never add staff identifiers, access tokens or real production URLs to public evidence.

| Intent | Read-only or disposable check | Pass evidence |
| --- | --- | --- |
| Proxmox guest inventory | On the host, run `qm list` and `pct list`. | Expected pilot guests exist and the chosen guest restarts without operator sign-in. |
| Dataset and pool health | Run `zpool status` and `zfs list` locally; review the output privately. | Healthy pool, expected dataset mounted, no surprise dependency on backup-only disks. |
| DNS resolver | Run `dig @"$PILOT_RESOLVER" "$PILOT_NAME" A`, then test a normal external name and a policy-approved blocked name. | Intended answer, expected blocking behavior, second resolver checked independently. |
| Reverse proxy | Run `curl --fail --show-error --silent --output /dev/null --write-out '%{http_code}\\n' "$PILOT_URL"`. | Expected response with normal cert validation. For an admin-only route, check denial explicitly from an unprivileged client rather than treating a non-200 as a broken service. |
| Docker lifecycle | From the pilot Compose directory, run `docker compose ps` and inspect `docker compose logs --tail 50` locally. | Running dependencies, no restart loop, and a separate user-path test passes. Logs can contain sensitive data. |
| Backup freshness | From the authorized backup profile, run `restic snapshots`, then restore to a scratch target. | New expected snapshot, restored file hash matches, no production path overwritten. |
| Database-backed app | Create a synthetic record, restart the pilot app, then read it and delete it. | Read succeeds after restart and a second test identity cannot see restricted data. |
| External heartbeat | Use a distinct test heartbeat and intentionally skip the expected interval. | External alert arrives; resume the test and confirm recovery. |
| Git access | Clone and push a disposable private test repo as an invited staff user; attempt read as an uninvited user. | Allowed employee succeeds; unauthorized user is denied. |

## Evidence to retain privately

For each test, record date, component, scoped test identity, expected result, observed result and who accepts or rolls back the change. Distinguish an operator observation from an automated assertion. Keep credentials, command output containing real network details and screenshots of staff activity out of shared reports. A suggested check becomes a verified result only after someone runs it and records the outcome.
