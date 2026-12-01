# LiveTop and power telemetry

## LiveTop: a fast view across virtualization layers

Existing dashboards made it hard to answer “which workload spiked just now?” LiveTop samples host cgroup counters for VMs, LXCs and nested containers, and reads per-guest network counters separately because those are not available from cgroup CPU and I/O stats.

| Metric | Definition and limitation |
| --- | --- |
| CPU | Delta in CPU time divided by elapsed time and logical CPU count. The percentage is of total host capacity, not of a single vCPU. |
| Memory | Current memory charged to the cgroup. For a VM, this does not substitute for guest application memory. |
| Disk | Byte-counter deltas where attribution exists. Unattributed QEMU disk I/O is displayed as unavailable, not zero. |
| Network | Guest-specific counters, converted to receive and transmit rates. |

Removing subprocesses from the sampling loop, caching cgroup discovery and backing off when nobody watched made the monitor cheaper to run. The June 2026 verification captured 17 workload rows and recorded service memory peak dropping from 134 MB to 10.6 MB after the optimization. This is an observed service metric from that run, not a benchmark guarantee.

## Power: label what the hardware can actually measure

The host exposed Intel RAPL CPU-package energy, but no whole-machine power sensor. The monitor therefore has two separate series: **measured CPU-package watts** and **estimated system watts**. The estimate combines the CPU measurement with assumptions for storage, board, expansion devices and PSU efficiency. Disk activity helps select an estimate rather than pretending to supply a watt reading.

Sampling is adaptive: fast when the dashboard is open, coarse when idle, with bounded SQLite history. Short views show instantaneous watts; long views aggregate energy by time bucket. Energy comes from integrating watts over elapsed time, not averaging chart points without weighting. The projected bill uses an editable tariff. The dashboard labels estimates, preserves missing data, and does not claim wall accuracy without a metered outlet.

The July 2026 verification observed both sampling cadences and confirmed that live and historical chart views rendered. No external meter validation is claimed.
