# GitHub documentation answers for the design review (A1 to A11)

Written by an agent on 2026-12-01, not reviewed by a person, quotes read on downloaded pages.

Pages were downloaded as Markdown from `https://docs.github.com/api/article/body?pathname=/en/<path>` into `/tmp/claude-20335/-home-dev-work-skills/fc0dca32-3e06-4262-b457-45078d657277/scratchpad/research-a/` (file names below). None of the downloaded pages carries a date line or version note; the REST pages state `X-GitHub-Api-Version: 2026-03-10`. Pages were fetched on 2026-12-01. Anything marked "(memory, not on the page)" is not documented in the downloaded text.

## For people

- **A1** Renaming the head branch of an open pull request closes the pull request (settled). The update endpoint lists no head field, so a new pull request is needed for a new head branch (partly: the page does not say it in words).
- **A2** Commits that reach the base branch by a direct push can mark the pull request merged (settled: "can be marked", direct push to the default branch is named); fork heads and who is shown as merger: the page does not say.
- **A3** Creating personal access tokens is a sudo-mode action; password, passkey, security key, GitHub Mobile, authenticator code or social-login email confirm it; the session lasts two hours and each sensitive action resets the timer (settled; the page does not name fine-grained tokens apart from classic).
- **A4** The collaborator gets access once they accept the emailed invitation (settled); whether the invitation expires: the page does not say.
- **A5** The page does not say whether the theme is stored per account or per browser.
- **A6** `Closes owner/repo#n` is the documented syntax for an issue in another repository, and only when the pull request targets the default branch (settled for syntax); permissions needed in the other repository: the page does not say.
- **A7** Partly: the page lists as unsupported for fine-grained tokens contributing to public repositories where the user is not a member, and to repositories where the user is an outside or repository collaborator; classic tokens are the documented route. Prefilling by URL is documented; expiry range in the form and an expiry mail: the page does not say.
- **A8** Settled: the fork form has an optional "Copy the DEFAULT branch only"; without it all branches are copied. Whether the box is ticked by default: the page does not say.
- **A9** Settled for the API: leaving `event` blank gives a PENDING review, `comments` carry the inline comments. `gh pr review` has no inline-comment flag. Who sees a pending review: the page does not say.
- **A10** The page does not say how far back the activity view or endpoint reaches.
- **A11** Setting "Approval for running fork pull request workflows from contributors" (Settings, Actions, General); three options, default is that all first-time contributors need approval (settled); the required role to read or change it: the page does not say outright (REST uses the "Administration" permission).

## For agents

### A1 Renaming the head branch; changing head of an open pull request

Files: `renaming-branch.md` (URL https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch), `rest-pulls.md` (https://docs.github.com/en/rest/pulls/pulls#update-a-pull-request).

Quote, renaming: "Branch protection policies are also updated, as well as the base branch for open pull requests (including those for forks) and draft releases. If the renamed branch is the head branch of an open pull request, this pull request is closed."

Quote, Update a pull request, body parameters: `title`, `body`, `state` ("Either open or closed."), `base` ("The name of the branch you want your changes pulled into. This should be an existing branch on the current repository. You cannot update the base branch on a pull request to point to another repository."), `maintainer_can_modify`. No `head` parameter.

Left open: no sentence says the head cannot be changed; that is read from the parameter list. Nothing on reopening a closed pull request after a rename (`state` accepts `open`, but the page does not say whether a pull request closed by a rename can be reopened or whether it keeps its head). Also nothing on the head repository. Trial needed only to confirm that a rename-closed pull request cannot be reopened.

### A2 Merged status after a direct push

Files: `about-merges.md` (https://docs.github.com/en/pull-requests/reference/pull-request-merges; the requested "About pull request merges" is now titled "Pull request merges"), `merging-pr.md` (https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request).

Quote, section "Indirect merges": "A pull request can be marked as merged if its head branch commits become reachable from the base branch outside that pull request. This can happen when the same commits are merged through another pull request or pushed directly to the default branch." and "Pull requests merged indirectly are marked as `merged` even if branch protection rules on that pull request were not satisfied."

Left open: the page says "can be marked", not "is". It says nothing about a head on a fork and nothing about whom the pull request shows as merging. `merging-pr.md` has no mention of indirect merges, forks or the merger's identity. Needs a trial for fork heads and the merger shown; also the base is "the default branch" in the example sentence, not other base branches.

### A3 Sudo mode for creating a token

File: `sudo.md` (https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/sudo-mode).

Quote: "Developer settings: Generating or removing a client secret, creating personal access tokens, revoking all tokens, or transferring a OAuth app" (list introduced by "including but not limited to").

Methods: "To confirm access for sudo mode, you can authenticate with your password. Optionally, you can use a different authentication method, like a passkey, a security key, GitHub Mobile, or a 2FA code." Sections also list "social login email". "Text messages are not supported for use on the sudo prompt. If you have registered SMS as the only 2FA method on your account, you'll be asked for your password to enter sudo mode."

Duration: "GitHub has a two-hour session timeout period before prompting you for authentication again. During this time, any sensitive action that you perform will reset the timer."

Left open: the page says "creating personal access tokens" without separating fine-grained from classic. Whether a prompt appears in a given session depends on the timer, so no trial is needed for the facts above.

### A4 Collaborator invitation

File: `invite.md` (https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository).

Quote, step 8: "The user will receive an email inviting them to the repository. Once they accept your invitation, they will have collaborator access to your repository." Also: "You can send an invitation to collaborate in your repository directly to someone on GitHub, or to the person's email address."

Left open: `grep -i "expir\|days"` finds nothing; the page does not say whether an invitation expires or for how long. (memory, not on the page: invitations expire after seven days.) Not verifiable here without the invitations page; a trial would be needed otherwise.

### A5 Theme storage

File: `theme.md` (https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-user-account-settings/managing-your-theme-settings; the path in the question's older form returned 404).

Nearest sentences: "You can manage how GitHub looks to you by setting a theme preference that either follows your system settings or always uses a light or dark mode." Steps: "click your profile picture, then click Settings" then the Appearance entry in the sidebar, "Under 'Theme mode', select the dropdown menu". The page does not say where the preference is stored (account or browser). The location under account settings is a hint, not a statement. A trial (set the theme, sign in from a second browser) would settle it.

### A6 Closing keyword across repositories

File: `linking.md` (https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue; the older path returned "No page found").

Quotes: "| Issue in a different repository | KEYWORD OWNER/REPOSITORY#ISSUE-NUMBER | `Fixes octo-org/octo-repo#100` |"; "You can link a pull request to an issue by using a supported keyword in the pull request's description or in a commit message. The pull request **must be** on the default branch."; "The special keywords in a pull request description are interpreted only when the pull request targets the repository's *default* branch. If the pull request targets *any other branch*, then these keywords are ignored, no links are created, and merging the PR has no effect on the issues."; "When you merge a linked pull request into the **default branch** of a repository, its linked issue is automatically closed."

Permissions: the only permission sentences are for the sidebar route: "Anyone with write permissions to a repository can manually link a pull request to an issue from the pull request sidebar." and "The issue and pull request must be in the same repository." The page says nothing about the permissions needed in the other repository for a keyword. (memory, not on the page: the person who merges or authors needs write access to the issue's repository.) Trial needed for the permission rule.

### A7 Fine-grained personal access tokens: limits, lifetime, prefill

Files: `pat.md` (https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), `patperm.md` (https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens), `tokexp.md` (https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).

Limits, section "Fine-grained personal access tokens limitations": "The major gaps in fine-grained personal access tokens are:" then "Using fine-grained personal access token to contribute to public repos where the user is not a member." and "Using fine-grained personal access token to contribute to repositories where the user is an outside or repository collaborator." and "Using fine-grained personal access token to access multiple organizations at once." Also: "Only personal access tokens (classic) have write access for public repositories that are not owned by you or an organization that you are not a member of." and "Outside collaborators can only use personal access tokens (classic) to access organization repositories that they are a collaborator on." And: "Tokens always include read-only access to all public repositories on GitHub." and "Each token can be further limited to only access specific repositories for that user or organization." Also: "A token cannot grant additional access capabilities to a user."

Endpoints and permissions (`patperm.md`, section 'Repository permissions for "Pull requests"'): `POST /repos/{owner}/{repo}/pulls` write PAT; `POST /repos/{owner}/{repo}/issues/{issue_number}/comments` write PAT; `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments` write PAT; `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews` write PAT. These are the permissions a token needs; they do not say whether a collaborator or outsider may use them.

Reading: for X as collaborator on another user's or an organisation's repository, the page lists this as an unsupported gap ("not permanent - GitHub is working to close them", "our public roadmap" is linked). It does not say what happens when tried (error, read-only, or works). Resource owner: "The token will only be able to access resources owned by the selected resource owner. Organizations that you are a member of will not appear if the organization has blocked the use of fine-grained personal access tokens."

Lifetime: step 7: "Under **Expiration**, select an expiration for the token. Infinite lifetimes are allowed but may be blocked by a maximum lifetime policy set by your organization or enterprise owner." The page gives no minimum or maximum for the form. The URL-parameter table says `expires_in`: "Integer between 1 and 366, or `none`" and "If not provided, the default is 30 days, or less if the target has a token lifetime policy set." Unused tokens: "GitHub automatically removes personal access tokens that haven't been used in a year." Token count: "There is a limit of 50 fine-grained personal access tokens you can create."

Mail before expiry: the page does not say; nearest sentences: "Upon reaching your token's expiration date, the token is automatically revoked." (`tokexp.md`) and "we highly recommend adding an expiration" (`pat.md`). (memory, not on the page: GitHub sends an email shortly before a token expires.)

Prefill: heading "Pre-filling fine-grained personal access token details using URL parameters": "You can share templates for a fine-grained personal access token via links. By directing users to token creation with relevant fields already completed ... " Example base URL `https://github.com/settings/personal-access-tokens/new` with `name`, `description`, `target_name`, `expires_in`, and `<permission>` such as `contents=read` ("Valid access levels are `read`, `write`, and `admin`"). `name` is at most 40 characters, `description` at most 1024. Not on the page: whether repository selection can be prefilled (no parameter listed).

Needs a trial: what a collaborator's fine-grained token actually does on a repository owned by someone else (open a pull request from a fork, comment); the expiry mail.

### A8 Forking

File: `fork.md` (https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo).

Quote, step 6: "Optionally, select **Copy the DEFAULT branch only**." and "For many forking scenarios, such as contributing to open-source projects, you only need to copy the default branch. If you do not select this option, all branches will be copied into the new fork." Also: "If you want to copy additional branches from the upstream repository, you can do so from the **Branches** page."

Left open: the page does not say whether the box is preselected, so "copies only the default branch unless asked otherwise" is not stated; the text reads the other way for the unselected box. (memory, not on the page: the box is ticked by default in the web form.) Nothing on the API or `gh repo fork` here. Trial or `gh repo fork --help` would settle the defaults for the CLI; not run.

### A9 Pending review via REST; gh pr review

File: `reviews.md` (https://docs.github.com/en/rest/pulls/reviews#create-a-review-for-a-pull-request). Local help: `gh pr review --help`, `gh version 2.105.0 (2026-11-17)`.

Quotes: "Pull request reviews created in the PENDING state are not submitted and therefore do not include the submitted_at property in the response. To create a pending review for a pull request, leave the event parameter blank." and for `event`: "The review action you want to perform. The review actions include: APPROVE, REQUEST_CHANGES, or COMMENT. By leaving this blank, you set the review action state to PENDING, which means you will need to submit the pull request review when you are ready." `comments` (array of objects): "Use the following table to specify the location, destination, and contents of the draft review comment." with `path` (required), `position`, `body` (required), `line`, `side`, `start_line`, `start_side`. Submitting: "Submits a pending review" at `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events`; also a "Delete a pending review for a pull request" section exists.

Who can see a pending review: the page does not say. (memory, not on the page: only its author.) Note the Submit section says leaving `event` blank there returns 422.

`gh pr review --help` flags: `-a/--approve`, `-b/--body`, `-F/--body-file`, `-c/--comment`, `-r/--request-changes`, plus `-R/--repo`. There is no flag for file, line or inline comments and no pending option; inline comments need `gh api`. Trial needed only for the visibility of pending reviews.

### A10 Retention of the activity view

Files: `activity.md` (https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/using-the-activity-view-to-see-changes-to-a-repository), `restactivity.md` (https://docs.github.com/en/rest/repos/repos#list-repository-activities).

Quotes: "The activity view lets you see a detailed history of changes to a repository, such as pushes, merges, force pushes, and branch changes, and associates these changes with commits and authenticated users." "You can choose to display direct pushes, pull request merges, force pushes, branch creations, and branch deletions." REST: `time_period`: "Can be one of: `day`, `week`, `month`, `quarter`, `year`"; `activity_type`: "`push`, `force_push`, `branch_creation`, `branch_deletion`, `pr_merge`, `merge_queue_merge`".

Left open: neither page gives a retention period. The `time_period` values are filters, not a statement of how far back data reaches. Needs a trial on a repository with old force pushes, or another source.

### A11 Approval of workflow runs from forks

Files: `actionsettings.md` (https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#controlling-changes-from-forks-to-workflows-in-public-repositories), `approving.md` (https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks, fetched through the old path), `restperm.md` (https://docs.github.com/en/rest/actions/permissions), `patperm.md`.

Setting: "Depending on the "Approval for running fork pull request workflows from contributors" setting, workflows on pull requests to public repositories will not run automatically and may need approval if: The pull request is **created by** a user that requires approvals based on the selected policy. The pull request event is **triggered by** a user that requires approvals based on the selected policy." Navigation: Settings, Actions, General.

Options: "**Require approval for first-time contributors who are new to GitHub**. Only users who are both new on GitHub and who have never had a commit or pull request merged into this repository will require approval to run workflows." "**Require approval for first-time contributors**. Only users who have never had a commit or pull request merged into this repository will require approval to run workflows." "**Require approval for all external contributors** All users that are not a member or owner of this repository and not a member of the organization will require approval to run workflows."

Default: "By default, all first-time contributors require approval to run workflows." (the page does not say which of the three radio options is preselected; it maps most naturally to "first-time contributors".) Override: "Modifying this setting overrides the configuration set at the organization or enterprise level."; and: "You might not be able to manage these settings if your organization has an overriding policy or is managed by an enterprise that has overriding policy." Not affected: "Workflows triggered by `pull_request_target` events are run in the context of the base branch ... will always run, regardless of approval settings." Waiting approvals: "Workflow runs that have been awaiting approval for more than 30 days expire and are marked as failed." Warning on page: a user with any commit or pull request merged does not need approval under the first two options.

REST (`restperm.md`): `GET` and `PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval`; body `approval_policy`: "Can be one of: `first_time_contributors_new_to_github`, `first_time_contributors`, `all_external_contributors`"; "OAuth app tokens and personal access tokens (classic) need the repo scope to use this endpoint." In `patperm.md` the endpoints sit under 'Repository permissions for "Administration"' (GET read, PUT write).

Who can read or change: the settings page does not name the role. Approving: "Maintainers with write access to a repository can use the following procedure to review and run workflows on pull requests"; "a user with write access to the repository must approve the pull request workflow to be run." Changing the setting: only the "Administration" token permission is documented (inference: repository administrators); (memory, not on the page: the Settings tab is for admins). The default for public repositories is stated only as the sentence above. A trial would settle the role.
