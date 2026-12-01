# One device, one identity

## The bug

The router handled DHCP and AdGuard Home handled DNS. The first sync treated a leased IP address as a device ID and only added entries. If a laptop went offline and another device got its lease, the new device could inherit the old name in DNS logs. This was an attribution bug, not just a messy list.

Moving DHCP to the server would have made office address assignment depend on it. Keeping DHCP on the router preserved the existing failure boundary. The sync consumes the router's leases and reservations instead.

## Source of truth by field

| Field | Preferred evidence | Rule |
| --- | --- | --- |
| Device identity | Observed MAC | Stable across lease changes in this network, not a universal person or hardware ID. |
| DNS client IP | Current DHCP ownership | Remove the previous binding before assigning the address to its new owner. |
| Display name | Manual name or supplied DHCP name | Preserve manual edits; weak inferred names must not overwrite stronger evidence. |
| Wi-Fi attachment | Positive station observation from a D-Link AP | An AP cache entry does not prove association. A partial AP snapshot is not a census. |
| NetAlertX presence | Active LAN scan | Enrich device metadata without publishing a partial AP result as a complete scan. |

The ER605 sync maintains one managed AdGuard client per MAC. Reconciliation runs in two passes: first detach stale managed IPs, then bind current ones. That prevents both bad attribution and conflicting assignments. Duplicate hostnames get stable distinguishing labels. The sync retains prior name quality so a temporarily silent device does not regress to a generic vendor name. An event watcher brings forward fresh sightings; a periodic run covers missed events.

For NetAlertX, a separate exporter writes the existing name map as ISC-style leases without querying the router again. Read-only observations from two D-Link APs add Wi-Fi attachment and band metadata. The importer does not let echoed IP addresses outrank the scanner's own measurements. I did not merge devices solely because names matched: session overlap showed several of those names belonged to different active devices.

## Verification

In the August 2026 runbook, of 111 observed devices, 58 initially had real names, 28 guessed names and 25 blank names. After the change the split was 80 real, 16 guessed and 15 blank. Sixteen devices had verified AP/band attribution. This is a recorded rollout snapshot, not a general detection-rate claim.

The [synthetic demo](../demo/) covers stale leases, ambiguous input and partial AP observations. It is deliberately not the original router integration.
