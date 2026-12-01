# Keeping a shared Linux dev VM usable

Multiple people and coding agents share compute, but not a working tree. Here are the failure modes that shaped the operating model.

| Symptom | What was wrong | Fix and verification |
| --- | --- | --- |
| SSH clients warned about a changed host key after a VM change. | Regenerating cloud-init media changed the instance ID, triggering host-key rotation. | Verified the legitimate fingerprint from the guest console first, then configured cloud-init to retain keys without disabling network initialization. Re-ran the triggering path rather than accepting a warning in the client. |
| macOS mounts dropped every few minutes. | A background job treated a privacy-denied directory read as a failed mount. A timeout could also kill its own SSHFS child. | Switched to mount-table checks and required sustained failure before destructive recovery. A later regression confirmed that SSHFS exit status alone was insufficient; poll the mount table after a remount. Test from the background-job context, not just a terminal. |
| The Linux guest was running short of disk. | Retired VM artifacts and caches remained on the working volume. | Checked for open handles before removing inactive artifacts, capped journal retention and expanded the virtual disk and guest filesystem online. The August 2026 run grew 64 to 96 GiB with no reboot; reported use after cleanup and expansion was 33%. |
| Server and laptop clones appeared current while work was missing. | Dirty changes and secondary worktrees are not represented by the default branch. | Kept the default mirror fast-forward only, checked secondary worktrees and tested recovery with a real snapshot, not just report mode. Keep generated output and secrets out of snapshots; alerts are not proof a backup succeeded. |
| Two remote agent sessions edited the same checkout. | Sessions shared one working directory even when acting on different work. | Gave each session its own git worktree while retaining a shared VM. Made worktree selection explicit before writes and verified separate sessions did not land in the default tree. |
| Stale dev servers and builds consumed shared resources. | Long-lived development servers and concurrent compiles outlasted the sessions that needed them. | Added bounded build concurrency and conservative stale-process cleanup. Use dry runs and narrow process ownership checks; where idle and stop are not atomically fenced, a race remains. |

The main lesson: verify the state users experience. A successful exit, clean default branch or process with a familiar name is not enough to prove a mount, a backup or a safe cleanup.
