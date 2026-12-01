# Monitoring the host, applications and network

| Tool | What it answers | What it does not prove |
| --- | --- | --- |
| Uptime Kuma | Did a service or synthetic check respond? | A homepage response does not prove login or data access works. |
| ntfy | Did a notification reach the intended device? | An on-host notifier cannot report its own absent host unaided. |
| Beszel | Which host or container showed sustained resource pressure? | A container CPU chart is not a wall-power meter. |
| LiveTop | Which workload spiked just now? | Unavailable cgroup metrics are not zero. |
| NetUsage | How many bytes did a Docker workload transfer? | Counts LAN as well as internet traffic; not a billing meter. |
| Power dashboard | How do measured CPU-package watts and estimated host watts vary? | No direct wall measurement without a meter. |

## Uptime Kuma and DNS probes

Build monitors for the user-facing route, then add checks for dependencies that are easy to misdiagnose. For DNS, run actual DoH/DoT queries with TLS validation rather than sending a probe to an HTTPS home page. Label TLS handshake plus query timings as such. The documented implementation monitored four upstream paths and used two consecutive observations before sending both down and recovery alerts. Validate with a disposable failing check and a recovery. Keep push endpoint URLs private; they can authorize submissions.

## ntfy, host checks and the missing-host case

Restrict publishing and subscription by role and use different channels for application status and infrastructure alerts. Schedule checks for disk and pool health, filesystems, required guests and backup freshness. Label failures and recoveries so repeated transitions are actionable. Send a test through the real notification path, including the receiving phone. Configure a separate dead-man heartbeat outside the host, then test a missed heartbeat; a local push service cannot reach you when the whole host is down.

## Beszel and Portainer

Use a hub and explicitly enrolled agents. The original deployment made the host and Docker workloads separate monitoring systems and verified named containers appeared. Verify with a short test workload and a dashboard user, then confirm guest reboot persistence. Treat Docker socket access as privileged, even when the socket is mounted read-only. If an office deploys Portainer, separate it from employee-facing services and restrict it to infrastructure administrators. Test access denial as well as administrator access.

## LiveTop, NetUsage and power

See [LiveTop and power telemetry](../observability.md) for the formulas, limits and observed memory improvement. NetUsage persists cumulative readings across collector restarts and records differences, not total counter values at each interval. Handle resets and newly seen containers explicitly. Validate attribution with a known transfer, test a restart, and document what the collector cannot see. Network activity from multi-stage proxy traffic can appear in more than one workload; don't sum it into a company internet-usage figure.

## Email alerts through a supported relay

The original failure had several layers: direct port 25 delivery did not work, the local alias database was missing, the ZFS notification program was not configured and relay authentication lacked its SASL module. Test the mail path in layers: local generation, queue, DNS, TLS authentication, relay acceptance and inbox delivery. Use an authorized authenticated relay and keep its credentials in a protected store. A clean local queue is not enough to prove delivery to the intended recipient. Keep an independent notification channel.
