# Deployment order and acceptance

## Decide where a failure should stop

Keep DHCP on network hardware so rebooting the server does not stop lease assignment. Keep health signals and recovery credentials accessible when the main data pool is unavailable. Treat the hypervisor, Docker socket, backup credentials and DNS policy as administrative surfaces. Do not grant application users access to them.

| Layer | Purpose | What should still work if it fails |
| --- | --- | --- |
| Router and APs | DHCP, routing and Wi-Fi | A host reboot should not stop address assignment. |
| Proxmox host | Guest lifecycle, storage and local metrics | An external observer should still report that the host is missing. |
| Lightweight infrastructure guests | DNS, file serving or dashboards, with independent storage where needed | The data pool can be offline without also losing every recovery tool. |
| Application workloads | Files, scanning, source control and internal services | A broken application update should not take down DNS or the host console. |
| Backup destination | Separate local archive and encrypted offsite copy | An isolated restore should work without the original guest being reachable. |

## Bring it online in stages

1. Install Proxmox on a dedicated boot device. Verify the console and management access from a separate admin device. Inventory disk serials privately and confirm which disks are truly unused before any destructive storage setup. Record boot, data and backup destinations separately.
2. Build a small guest for each role that needs an independent lifecycle. Use a dedicated worker VM for development and a deliberately scoped runtime for containers. For a new office, consider a Docker VM if the isolation or support tradeoff is better than a nested Docker LXC.
3. Deploy DNS to a pilot client first. Validate local names, normal external lookups and intended blocked lookups. Confirm fallback behavior before changing DHCP for the whole office.
4. Bring up a private reverse proxy and trusted TLS. Test a named service as an ordinary employee rather than only as admin. Directory landing pages are navigation, not access control.
5. Create backup jobs and test a restore before putting primary business records on the platform. Test an alert from inside the host and a missed heartbeat from outside it.
6. Deploy one stateful workload at a time. Record its persistent paths, database, dependencies, backup coverage, sign-in path and rollback plan. Reboot a pilot guest and confirm it resumes without someone opening a session.

## Acceptance checklist

- Confirm employee, administrator and off-network behavior separately. Keep a working console session during access changes.
- Test DNS with normal and failed-primary scenarios. Check whether clients alternate resolvers even when the primary is healthy.
- Restore one business-like file and one disconnected guest using an independent copy. Record timestamps, hashes and missing dependencies.
- Confirm alerts reach someone who can act. Include the service owner and escalation route in the private handover.
- Make a written plan for who owns updates, access revocation and backup credentials. Leave destructive remediation as an explicit, reviewed step.
