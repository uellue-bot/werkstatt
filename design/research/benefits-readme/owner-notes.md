# Notes of Werkstatt's owner, for whoever rewrites the README

Written down from what the owner (Werkstatt's principal) said at the terminal on 2026-12-18 and 2026-12-22, word for word (typing included); the bold lines are the questions they were answering, put by the session in short. They are the owner's own first-hand words. The owner is away and cannot be asked further. Some passages speak of devvm (the tool that creates the machines) and of the kaizen plugin, both of the same owner; they are left in where they explain Werkstatt. A colleague's name is replaced by "[a colleague]".

This file is a record of what was said, not design text: it decides nothing in `design/design.md`.

## 2026-12-18

"For that reason the attempts on the README all focused on "reasonable reasons". However, they didn't capture why to do it with devvm and not straight libvirt, docker, podman, devcontainer, ... For me the reason was that I found these tools to general and actually too capable. That means I need to know and understand what I want from them, how to use them for the purpose of working on code reasonably safely, etc. Also, once I worked with Claude more I found the chat interface not very suitable to work on code, and I also found it socially inappropriate to have an agent act under my name and identity. Hence the idea to give you your own account. Also, I found it tedious to worry about permissions, limitations etc. I wanted to create sth where I could let you work freely without having to constantly worry about maintaining barriers and enforcing rules. I could go on, but I think you understand what I mean."

**How did you let an agent work on code before devvm?**

"I was running it "bare metal" in VSCode, to my shame. Also started with GitHub Copilot and locally hosted Qwen, which was a dumpster fire. I then moved to devcontainer. There I was limited by it being a container while I wanted to work on modama, which needs docker compose and does "many things". I felt that the environment would be come so warped that one couldn't properly judge what was going on. With devcontainers I didn't like that one had to edit a dense configuration file, and that it didn't have all the necessary commands to manage the life cycle of a devcontainer. I needed docker ps to figure out what was running, docker commands to shut down stuff and prune, and got confused with all the hashes of all the containers running at that time, not only mine. Also, I was afraid to accidentally misidentify a container and kill an active service or disrupt someone's work. With some experience of bare metal agents, I realized that one really has to surround it with barriers so that one can let it loose and not watch everything it does. That means having anything out of reach that could cause more damage than what one is willing to absorbe."

**Was there a moment when you said "enough, I'll build something"?**

"that was me looking at how to set up VMs with libvirt, like my colleague did. I said I just want "some VM that works", my repo and its dependencies, Claude, and tools to manage the VM life cycle. Specifically, devvm started out as a script to bring up a VM that can run modama. Then I realized that pretty much everyone may want to have sth. Since it is also my mission to be a pathfinder for the rest of the institute and make sure we all work reasonably safely, I realized that pretty much everyone will run bare metal agents unless we show people a very easy path to run them in isolation without needing to be an IT systems engineer. So, essentially, "install this thing from there, then follow the instructions and you'll have a working VM where you can go ham with Claude in no time"."

**An agent acting under your name: when did that become uncomfortable?**

"just posting sth that I copied from a chat window, that wasn't written in the words I'd use, and that I didn't understand just felt wrong. The concept of a "meat proxy" just also hurts my pride -- I want to be me, and not an LLM. But I am fine with an LLM doing work for me, and have no issue to admit that I only understand half of it, but it looks sane at a glance, passes tests and works when I try it, so LGTM! However, I would feel bad to pretend I'd understand it. Keeping the two clearly separated keeps everything "right", "in balance", "at peace with itself" in a way. You know, like a mathematical proof that just reduces to "True"."

**What did the worrying about barriers look like before Werkstatt?**

"the uneasy feeling to have given permission, but knowing that now a LOT of things are in reach. Also, I saw Qwen using my colleague's Conda environment when I told it to look for the right conda environment to use. Just a whole mess. Also knowing that mere instructions are a weak safeguard, and maintaining barriers just needs a proper protection domain enforced by battle-hardened code and not sth vibe coded in the last week."

**devvm gives the isolated machine: what was still missing, that Werkstatt became a project of its own?**

"It was the integration with GitHub that was missing. Realizing that an IDE is simply not the right tool anymore. I played around in Modama with the work on AI search, and lost track in the chat about everything what was going on. We ended up building a "wish.com" issue tracker. Then I said, "why not use a proper, proven issue tracker plus code review and development workflow tool", of which GitHub is one that I already used a lot before. Together with the separate bot identity that is what set Werkstatt in motion. Also, I realized that for kaizen to work one needs some way to send issues to other projects that one isn't working on right now, and to also park ideas where they wouldn't get lost. Only the ledger in the repo started feeling out of place, and the proper place would be the issue tracker."

**What was working with an agent like before the kaizen plugin?**

"Working "bare metal" with an agent did work OK, but I'd have to apply my domain knowledge on product management and development processes myself. Sicne not everyone has that background, I saw this as a way to, first, make my life easier so I don't have to drive this process by hand all the time, but can say "do the kaizen thing on that idea". Also, I am hoping that it will help colleagues do get it right the first time without needing to know WHY this works -- it should just work like ~*magic*~! Also, I see the capabilities of agents to improve their own prompts as a key towards rapid improvement. We are doing this here right now! That's the debrief skill and the heart of kaizen, why the agent and I picked that name."

**Who reads the README, and what do they do in the ten minutes after?**

"A colleague who works with agents, in principle, got uncomfortable after realizing what could happen (see our FMEA...), but also not ready to become a containerization and virtualization expert. I hand them the link to devvm and werkstatt, they're like "Bin ich schon drin? Das war ja einfach!" and they work happily ever after with an appropriate level of protection. [A colleague], btw, is already using an older version of devvm and seems quite happy with it!"

**On the session's summary of the answers ("the person should need to know less, worry less and pretend nothing"):**

"I think that's the core. I'm not sure if I'd use exactly these words in a README, but it really hits the core of it."

## 2026-12-22

**On the sentence "mere instructions are a weak safeguard": where does it belong?**

"That is more sth "working with agents" in skills, but belongs in both devvm and werkstatt why it is built that way -- externally enforced barriers instead. So important for both "why this and not just bare metal plus tool's own safeguards"."

**On two drafts of devvm's README, why one reads better:**

"on first glance I prefer [the first]. The other one shows some commands with no reason why -- pretty unclear"

**On whether a README may quote them:** the owner left it to the session; the session's choice is that a README states the reasons in its own voice and quotes nobody.
