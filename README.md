# Proxmox for a small office

A practical guide and engineering case study from a small-office Proxmox deployment: DHCP and DNS identity, a shared development VM, host observability, and disaster recovery. The system was designed and operated with AI-assisted implementation. The decisions, failure investigations and verification matter more than the service list.

| Start here | What the case demonstrates |
| --- | --- |
| [One device, one identity](docs/network-identity.md) | Fixed DNS attribution after DHCP reassignments and combined information from three network devices without corrupting presence history. |
| [Keeping a shared Linux dev VM usable](docs/dev-vm.md) | Debugged SSH key churn, false remounts, disk pressure, checkout contention and runaway background processes. |
| [LiveTop and power telemetry](docs/observability.md) | Built low-overhead live views, defined what each metric measures and kept estimates separate from sensor data. |
| [Storage and recovery](docs/recovery.md) | Verified a file restore by hash and proved an archived container could boot in isolation. |

## Deploying your own setup

Start with the [small-office deployment guide](docs/office/README.md), then use the [pilot acceptance checklist](docs/office/acceptance-tests.md) to verify each layer before onboarding staff.

## Architecture

```mermaid
flowchart LR
  R[ER605 DHCP router] -->|leases and reservations| I[Device identity]
  A[D-Link access points] -->|positive Wi-Fi sightings| N[NetAlertX]
  I -->|managed client names| D[AdGuard Home]
  I -->|lease-derived names| N
  S[LAN scanner] -->|presence measurements| N
  P[Proxmox host] --> V[Shared Linux dev VM]
  P --> G[VMs and containers]
  P --> T[LiveTop and power telemetry]
  G --> Z[ZFS service data and guest backups]
  Z -->|encrypted before upload| B[Offsite store]
```

## Try the network example

Run `python3 -m unittest discover -s demo -v` from the repository root. The stand-alone demo exercises the reconciliation rules using synthetic records. It has no network access, router login code, dependencies or production configuration.

All measurements are historical observations from the private operating notes, not a live status report or benchmark. This repo is a documented subset of the implementation with fictional examples. Infrastructure endpoints, identities, credentials and operational runbooks are intentionally left out.
