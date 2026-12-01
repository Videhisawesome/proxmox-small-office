# Storage and recovery

ZFS snapshots support local consistency and recovery; an encrypted offsite repository addresses loss of the host or pool. The backup covers service data and guest images. Restic encrypts before upload; the upload identity is scoped to its backup storage rather than the rest of the storage account. Recovery materials must be recoverable independently of the pool they unlock.

In August 2026, a roughly **6 GB file was restored from the offsite repository** and its SHA-256 matched the original. Separately, a guest image was downloaded, checked against its original hash, restored and booted with its production network attachment removed. The second test matters: an archive that passes an integrity check is not, by itself, proof that it can boot. Removing its network attachment lets the restored guest start without duplicating the live guest's IP or MAC.

Those tests establish the two specific recovery paths, not full coverage of all current guests. A future drill should record elapsed restore time, dependency gaps and the date of the last recoverable copy.
