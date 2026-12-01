# Windows on Proxmox

## Local devices and USB passthrough

Inventory only the devices the guest needs. Keep host input or recovery hardware reserved for the host. Where appropriate, choose a stable physical port mapping for replaceable devices, then test hot unplug/replug, a guest restart, and a host restart. Record the mapped function, not a public serial number or a desk location. If hardware is absent, test that the host boots normally without it.

## SMB and scheduled updates

Use a known-good SMB share and test under the affected account first. If the network path resolves but SMB still fails, check the Windows Workstation service and client policy before weakening sharing. Don't expose SMB to the internet or undo authentication to make it work. Configure managed restart windows with active hours and test an actual update cycle; don't disable security updates to avoid a surprise reboot.

## Disk protection and wake behavior

Separate the threat models: Windows guest disk encryption protects the guest image when offline; it does not protect against a compromised running host. Capture the recovery material independently and test how operators would retrieve it with the vault or guest offline. Verify the recovery path before relying on any auto-unlock setup.

Wake-on-LAN has separate layers: reaching the network, waking the physical host where supported, and starting the Windows guest. Test each separately. A sleeping physical host cannot respond to a guest-management action, and disk encryption or firmware behavior may prevent unattended recovery. Keep a console path and do not publish administrative interfaces to solve wakeup.
