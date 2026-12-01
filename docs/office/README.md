# Small-office deployment guide

This guide describes a real Proxmox deployment with all site-specific values replaced or omitted. Setup steps are reusable guidance, not a claim that these exact instructions were run on a fresh host. Verification notes describe what was checked in the original deployment. Treat old versions, resource figures, timings and test results as historical. Read each project's current install and upgrade notes before deploying it.

| Area | Services and operational topics |
| --- | --- |
| [Deployment order and acceptance](deployment.md) | Proxmox, dependency isolation, recovery console, rollout and rollback |
| [DNS and private access](network.md) | AdGuard Home, fallback DNS, Caddy, Homepage, Tailscale, LAN hardening, DNS rollups |
| [File and document collaboration](collaboration.md) | Samba, Nextcloud, Collabora, Google OIDC, Paperless-ngx, Immich |
| [Credentials and source control](credentials-source.md) | Vaultwarden, Forgejo, database migration and account onboarding |
| [Windows workload](windows.md) | Proxmox Windows guest, USB, SMB, maintenance, disk protection and Wake-on-LAN |
| [Monitoring and alerts](monitoring.md) | Uptime Kuma, ntfy, Beszel, LiveTop, NetUsage, power, Postfix and external heartbeat |
| [Backups and updates](maintenance.md) | Guest archives, ZFS snapshots, Restic, Drive authentication, Docker updates and restore drills |
| [Pilot acceptance tests](acceptance-tests.md) | Test commands and what passing evidence actually looks like |
| [Development operations](development.md) | Linux dev VM, preview server, shared files, agent limits, checkout recovery and deployment checks |

**Inventory boundary:** This is not a live inventory. The docs cover the reusable office services and workflows evidenced in the runbooks. Stirling-PDF is historical and retired in this deployment. Portainer was used for management; application-owned production systems, family/personal projects, proprietary workflows, temporary experiments and raw internal configurations are not published. Evaluation or exclusion from an update list does not prove a service ran.
