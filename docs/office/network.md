# DNS, names and private access

## AdGuard Home

Install the resolver separately from heavy applications. Configure upstream resolvers and retention, then test from a pilot endpoint before advertising its address via DHCP. Check a locally defined name, a public name and a known policy test name. Query from a client rather than only from the resolver itself. Record whether IPv6 advertises another resolver.

The router remains responsible for DHCP. AdGuard's own leases therefore cannot supply all device names. See the [MAC-based reconciliation design](../network-identity.md) for how stale assignments were removed and manual names preserved. Treat a real MAC or client history as private operational data.

A later deployment switched from per-query cloud filtering services to local policy lists. Roll out changes to a test client, check an allowed and blocked category, and watch memory use and false positives. Test exempt and default behavior independently. Document who approves exceptions; don't publish client identifiers.

## Independent DNS fallback

Place the secondary where it survives the primary service failure you're planning for. The deployment used a separate forwarding resolver with an encrypted upstream and checked it independently. An external resolver configured in plaintext is not equivalent to a provider's DoH or DoT filtering tier. Verify actual transport and policy, not only a successful A record. If a client can query both paths concurrently, give those paths comparable filtering and internal-name behavior or document the difference before pilot rollout. Rollback: restore the previous DHCP resolver settings and renew the test lease.

## Caddy and Homepage

Map internal DNS names to the reverse proxy, and configure one upstream per service. Decide whether to distribute an internal CA to managed clients or use a domain you control and an appropriate certificate flow. Trust the CA certificate, not a bypass of certificate checking. Do not distribute CA private keys. Some clients have their own trust store. Test redirects, file uploads and WebSockets where that application uses them, then test an unauthenticated request. Keep administrative UIs private.

Homepage is a jump page, not an authorization layer. Group entries by employee tasks and infra ownership. Check each destination as an employee and remove stale links after retiring a service. Use read-only widget credentials where practical and keep their values out of configuration committed to Git.

## Tailscale and split DNS

Enroll approved endpoints, restrict access by role, and approve subnet routes only when those routes are actually needed. Point the private DNS suffix at a reachable private resolver, not all employee DNS traffic at the office by default. Test an allowed client, a denied client, address overlap and resolution outside the office. A route that is advertised is not necessarily approved or usable; a resolving name does not prove the service is authorized. Keep console access while changing policies.

## Network hardening and DNS history

Review automatic port mappings and guest/office separation. Change one policy at a time and verify each device class still performs its intended job. Use the inventory UI for day-to-day presence rather than publishing traffic records. For historical DNS analytics, resolve an IP to the device that owned it at event time: timed lease/scan history first, session intervals next, current state as a lower-confidence hint. Keep unresolved records unresolved instead of silently crediting the latest owner. Avoid collecting or retaining individual browsing data without a clear policy and appropriate authorization.
