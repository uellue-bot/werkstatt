# Why Werkstatt exists: the owner's words

The owner's own words (`[answered]`) and their words as quoted by texts others wrote (`[relayed]`), filed under the headings of a switch interview by the session (Claude Opus 5.5) on 2026-12-23. The words are the owner's; the filing is the session's. `[answered]` lines from `owner-notes.md` beside this file (the owner's notes, 2026-12-18 and 2026-12-22) are cited by date; the quotes keep the owner's typing. `[relayed]` lines are quoted in `design/design.md` or `design/requirements.md`, both written by agents and not reviewed by a person as a text; the round numbers point to `design/record/debriefs/fmea-collection.md`.

## Before

- [answered] "I was running it "bare metal" in VSCode, to my shame. Also started with GitHub Copilot and locally hosted Qwen, which was a dumpster fire. I then moved to devcontainer." (notes, 2026-12-18)
- [answered] On devcontainers: "I didn't like that one had to edit a dense configuration file, and that it didn't have all the necessary commands to manage the life cycle of a devcontainer. I needed docker ps to figure out what was running, docker commands to shut down stuff and prune, and got confused with all the hashes of all the containers running at that time, not only mine." (notes, 2026-12-18)
- [answered] "that was me looking at how to set up VMs with libvirt, like my colleague did." (notes, 2026-12-18)
- [answered] The tools: "why to do it with devvm and not straight libvirt, docker, podman, devcontainer, ... For me the reason was that I found these tools to general and actually too capable. That means I need to know and understand what I want from them, how to use them for the purpose of working on code reasonably safely, etc." (notes, 2026-12-18)
- [answered] Relying on the agent tool's own safeguards: "the uneasy feeling to have given permission, but knowing that now a LOT of things are in reach." and "knowing that mere instructions are a weak safeguard, and maintaining barriers just needs a proper protection domain enforced by battle-hardened code and not sth vibe coded in the last week." (notes, 2026-12-18)
- [answered] Working through a chat: "once I worked with Claude more I found the chat interface not very suitable to work on code" (notes, 2026-12-18); "I played around in Modama with the work on AI search, and lost track in the chat about everything what was going on. We ended up building a "wish.com" issue tracker." (notes, 2026-12-18)
- [answered] Posting the agent's work under one's own name: "just posting sth that I copied from a chat window, that wasn't written in the words I'd use, and that I didn't understand just felt wrong." (notes, 2026-12-18)
- [relayed] "I have too many. I think the total may be around 15-20 across maybe 10 projects or so -- I need to reduce, delegate, streamline, batch-process, automate to reduce task switching" (`design/requirements.md`, 1.3, 2026-11-24)

## Push

- [answered] "I saw Qwen using my colleague's Conda environment when I told it to look for the right conda environment to use. Just a whole mess." (notes, 2026-12-18)
- [answered] With a devcontainer: "I was limited by it being a container while I wanted to work on modama, which needs docker compose and does "many things". I felt that the environment would be come so warped that one couldn't properly judge what was going on." and "I was afraid to accidentally misidentify a container and kill an active service or disrupt someone's work." (notes, 2026-12-18)
- [answered] "I said I just want "some VM that works", my repo and its dependencies, Claude, and tools to manage the VM life cycle." (notes, 2026-12-18)
- [answered] "I found it tedious to worry about permissions, limitations etc." (notes, 2026-12-18)
- [answered] "It was the integration with GitHub that was missing. Realizing that an IDE is simply not the right tool anymore." (notes, 2026-12-18)

## Pull

- [answered] "Tools and infrastructure to coordinate agentic workflows" (the first README, written by the owner, commit cd56138, 2026-11-26)
- [answered] "I wanted to create sth where I could let you work freely without having to constantly worry about maintaining barriers and enforcing rules." (notes, 2026-12-18)
- [answered] "With some experience of bare metal agents, I realized that one really has to surround it with barriers so that one can let it loose and not watch everything it does. That means having anything out of reach that could cause more damage than what one is willing to absorbe." (notes, 2026-12-18)
- [answered] "I also found it socially inappropriate to have an agent act under my name and identity. Hence the idea to give you your own account." (notes, 2026-12-18)
- [answered] "I want to be me, and not an LLM. But I am fine with an LLM doing work for me, and have no issue to admit that I only understand half of it [...] However, I would feel bad to pretend I'd understand it. Keeping the two clearly separated keeps everything "right"" (notes, 2026-12-18)
- [answered] "why not use a proper, proven issue tracker plus code review and development workflow tool", of which GitHub is one that I already used a lot before. Together with the separate bot identity that is what set Werkstatt in motion." (notes, 2026-12-18)
- [answered] "for kaizen to work one needs some way to send issues to other projects that one isn't working on right now, and to also park ideas where they wouldn't get lost." (notes, 2026-12-18)
- [answered] On "externally enforced barriers instead": "So important for both "why this and not just bare metal plus tool's own safeguards"." (notes, 2026-12-22)
- [relayed] "Aims: acceptable risk, detection, limited reach, recovery. Constraint: as smooth as today or better; the unsafe way needs a specific action." (`design/design.md`, section 0, round 8; the round's words: "We need to find a good balance with acceptable risk, good detection if/when things turn south, limited reach, and recovery", `design/requirements.md`, 3.1.3)
- [relayed] "Generally, IF we do our job well here, we may actually improve security over the situation before AI agents." (`design/requirements.md`, 3.1.3, round 1)
- [relayed] The benefit sought is "more work done per unit of the principal's attention, not more agents" (`design/requirements.md`, 1.3: an agent's summary of the owner's answer, marked [answered] there)

## Anxiety

- [answered] Not wanting "to become a containerization and virtualization expert" (notes, 2026-12-18, on the reader)
- [relayed] Whom the guards protect against: "For productive work I have to choose agents I trust"; the guards are against outside influence that turns or tricks an agent or a person, "not the agent in itself being hostile". (`design/design.md`, section 0, round 76)

## Habit

- [answered] "I realized that pretty much everyone will run bare metal agents unless we show people a very easy path to run them in isolation without needing to be an IT systems engineer." (notes, 2026-12-18)

## For whom, and for whom not

- [answered] "A colleague who works with agents, in principle, got uncomfortable after realizing what could happen (see our FMEA...), but also not ready to become a containerization and virtualization expert. I hand them the link to devvm and werkstatt, they're like "Bin ich schon drin? Das war ja einfach!" and they work happily ever after with an appropriate level of protection." (notes, 2026-12-18)
- [answered] "it is also my mission to be a pathfinder for the rest of the institute and make sure we all work reasonably safely" (notes, 2026-12-18)
- [relayed] "Users: the principal first, then a modama colleague who knows devvm [...]; nobody beyond that for now" (`design/requirements.md`, 1.4, 2026-11-24; an agent's paraphrase marked [answered] there; older than the notes)

## The variants

- Nothing first-hand found (VM or container; Debian, Ubuntu or Rocky). See `why-derived.md`.

## No longer needed

- [answered] On the summary "the person should need to know less, worry less and pretend nothing": "I think that's the core. I'm not sure if I'd use exactly these words in a README, but it really hits the core of it." (notes, 2026-12-18)
- [answered] "install this thing from there, then follow the instructions and you'll have a working VM where you can go ham with Claude in no time" (notes, 2026-12-18)
- [answered] On the kaizen plugin, which the machine gets: "make my life easier so I don't have to drive this process by hand all the time, but can say "do the kaizen thing on that idea"" (notes, 2026-12-18)

## Not to be used

- [answered] "On whether a README may quote them: the owner left it to the session; the session's choice is that a README states the reasons in its own voice and quotes nobody." (notes, 2026-12-22)
