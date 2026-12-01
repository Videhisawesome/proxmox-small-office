# Shared development without a shared checkout

Start with an isolated development guest and versioned access policies. Use named user accounts with their own Git identity. Give each agent session a dedicated worktree and its own bootstrapped dependencies where isolation requires it. Keep lockfile changes visible. Restrict people to the repos and shared folders they need. A common VM does not imply a shared filesystem checkout or shared credentials.

## Preview and collaboration

Expose an internal preview through an approved authenticated or private route. Verify the exact path and expected build from a second client. A local build preview command can appear to start while serving stale output or failing on the network; test the delivered HTML and one referenced asset, not merely process exit. Avoid using preview servers as a production deployment. Use a narrowly scoped shared folder for approved assets, with read/write behavior tested under each role.

## Day-to-day failure checks

- **Mounts:** Check the OS mount table from the actual scheduled process context. Avoid treating privacy-denied directory reads as proof a share disappeared. Verify after recovery and only escalate after sustained failure.
- **Git drift:** Check the default branch, dirtiness and secondary worktrees separately. A fast-forward mirror should refuse divergence. Verify retrieval of a disposable snapshot and exclude sensitive files before any push. If a credential ever reaches a remote, rotate it; deleting the branch does not revoke the credential.
- **Disk pressure:** Identify open files and active processes before removing anything. Verify the guest sees new capacity after an online expansion. Treat storage shrink as a separate migration, not undo.
- **Agent resource limits:** Monitor memory and disk; set bounds on build concurrency. Before stopping an idle worker, recheck ownership, activity and process identity. A dry run and an idle detection rule reduce risk but do not eliminate race conditions.
- **Release checks:** A queued change is not a deployed change. Separate repository state, staging results, production release outcome and actual served version. A failed check is a lead, not a cause for an unrelated deploy hold.

For the underlying incidents and original verification, see the [development VM case study](../dev-vm.md).
