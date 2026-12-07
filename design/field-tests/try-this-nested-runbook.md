# Field test: the first try-out in a nested workstation VM

The principal follows `design/runbooks/try-this.md` (branch `try-this-draft`) on a fresh Debian 13 VM, `ft-ws`, that plays their workstation; devvm's prerequisites are missing on purpose. The work in the agent machine is the fix of `uellue-bot/devvm#13`. Once, as real work; `ft-ws` has a snapshot `fresh` from before step 1. The release and the move to the real host come afterwards, outside this run.

Layers: the principal types in an SSH session on the build machine, inside the recording; from there `devvm ssh` leads into `ft-ws`; Werkstatt makes the agent machine inside `ft-ws` (a third level of VMs). The directing session runs on the build machine and reads the recording there.

Safety: everything runs in VMs on the build machine. What the commands do on GitHub stays on the bot's forks and the principal's invitations. The recording keeps everything the terminal prints: tokens go only into prompts that do not echo; `claude setup-token`, which prints its token, is run outside the recording.

## Set-up (directing session, done)

```sh
# ft-ws: 12 cores, 20 GB, 150 GB thin disk, nothing shared; made from an empty project in /home/dev/wt/ft/proj
# checked inside: Debian 13, /dev/kvm present; git, curl, python3, script there; gh, virsh, virt-install, virtiofsd, claude missing
# snapshot "fresh" taken right after
```

## The run

```sh
export FIELD_TEST_DIR=/home/dev/field-tests                  # the run's evidence folder, private, outside the repositories
R=/home/dev/.claude/plugins/cache/uellue/kaizen/0.6.1-dev.2/scripts/record.sh
bash "$R"                                                   # 1. start the recording; it says the folder it writes to
# field test: probe                                         # 2. type this line; the directing session reads it back to check the channel
cd /home/dev/wt/ft/proj && devvm -n ft-ws ssh               # 3. into the workstation VM
# 4. in ft-ws: follow design/runbooks/try-this.md from step 1; the work: --from https://github.com/modama-rdm/devvm, issue 13
# 5. notes at any prompt as comment lines: # like this
exit                                                        # 6. leave ft-ws, then exit once more to end the recording
```

Outside the recording, whenever the page reaches its Claude token step: make the token in a separate terminal (`claude setup-token` on any machine with Claude Code) and put it into a file of mode 600 in `ft-ws`, for example with `devvm -n ft-ws cp FILE :claude-token` from `/home/dev/wt/ft/proj`.

Inside `ft-ws`, when devvm asks for the size of new VMs, give the agent machine 4 cores, 6144 MB and 40 GB.

## Afterwards

```sh
bash "$R" --pack                                             # one archive of the run, to look through before anything leaves
```
