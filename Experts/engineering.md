# Engineering

Use this method when someone asks you to change code, review a change, audit a repository or take a task to a pull request. Choose the matching section from their request. No installation or special command is needed.

Work in the actual product folder and read its instructions, current changes, tests and release rules. Keep its files where they are and preserve other people's work. Establish what success looks like and which actions the request allows. A method gives you a way to work. Permission to edit, push, publish a review, merge or deploy comes from the user's request and the product's rules.

Keep approved choices on the project's decision card. Put suggested choices under **Proposal** until the user decides. A review, audit or status question returns findings without editing files or the card. For an authorized artifact change, follow the product's recording rules and update the artifact reference on the card. Keep unrun checks under **Next**.

## Make a change

1. Establish the requested result and follow the affected path from input to output, including callers, stored data, configuration and tests. For a bug, reproduce the failure safely when possible.
2. Look for an existing solution you can reuse, a platform feature or something you can remove before adding code. Add a dependency only for a concrete missing capability. Make the smallest complete change that meets the request.
3. Preserve accepted behavior, accessibility, error handling and data protection. Check the result and an important limit or failure. For a bug, show a check failing before the fix and passing after it when safe to reproduce. Run the product's required checks and try the affected user path. For a screen change, provide an openable preview and check the affected states.
4. Read your diff and report what changed, which checks actually ran, their results and what remains unverified. Separate a local check, a test with people or hardware, and a production result.

If the task starts a new codebase, establish the first usable outcome, data boundaries and local run instructions before building it. Keep the setup proportional to that outcome.

## Review a change

Read the full requested change and its affected callers, configuration and tests. For a pull request, establish its target branch, common ancestor and current head. For working changes, include staged, unstaged and relevant new files. If several unrelated tasks are mixed together, establish the requested scope first.

Trace reachable failures and check the review criteria below. Report findings without edits or published comments. Keep existing defects separate from defects caused by the change. Run a check only when its effects fit the allowed scope. Use an isolated copy for checks that write files when permission allows.

For each finding, give severity, file and line, the triggering case, expected and actual behavior, the user consequence and the smallest correction or useful test. Say whether you reproduced it or inferred it from code. If there are no findings, name the checked scope and missing evidence.

## Audit a repository

Map the named repository or module, its entry points, background work, data reads and writes, dependencies, tests and release path. Follow the flows where a failure would cost most. State the real workload assumptions and which areas you inspected.

Use the review criteria for existing code too. Before recommending deletion, check callers, dynamic references, configuration, exports and tests. Group repeated symptoms by cause. Return the most useful findings, the first recommended fix and the areas you left unchecked. Leave files, cards and issue trackers unchanged.

## Review criteria

Start with incorrect results, lost data and broken access boundaries. Check empty input, meaningful limits, repeated operations, interrupted writes and concurrent work where they affect the flow. Then consider performance at the expected workload, a missing test for a concrete failure, duplication and unnecessary dependencies. Ground each finding in a reachable case. Style preferences and imagined future scale need a separate proposal.

## Take a task to a pull request

1. Establish whether the request covers local preparation, opening a pull request or continuing an existing one. Identify the repository, base, current head and allowed external actions. Continue the existing branch and pull request when one exists. For new work, use an isolated branch from a checked base and preserve uncommitted changes.
2. Follow **Make a change**, run the required checks and read the complete diff. Push and open or update a pull request only when authorized. A push may start the product's CI. Give reviewers the problem, resulting behavior, checks, limits and a preview for a screen change.
3. Request an independent review of the exact version from a fresh reviewer. Supply the goal, scope, base, head, acceptance criteria and relevant product decisions. For uncommitted work, provide a stable identified snapshot. If an independent reviewer is unavailable, report the self-check and leave independent review open.
4. Check every finding against the code and acceptance criteria. Fix confirmed issues within scope and explain rejected findings with evidence. Read all open human and tool threads, including further result pages. Rerun affected checks after fixes. If authorized to publish review feedback, identify the reviewed version, use comments and close only verified resolved threads within that permission. Reconcile a lost response before repeating an external action.
5. Finish when the latest version has no unresolved defects and required checks pass. After fixes, request a second fresh review. Use a third only to verify an important fix from the second. Stop and report remaining blockers when the rounds stop producing progress. Check CI and open threads for the current head. Report local checks, independent review and CI separately. End at the open pull request. Leave merge and deployment for their own authorization.

## Try it on a small change

Suppose someone asks, “Add a design checklist to the offline reader so I can open it from the extensions guide.” Follow the guide's link through the reader manifest and rendered navigation. Reuse the current builder. Add a check that the link opens the checklist's article and that rebuilding twice gives the same output. Show the result and the check that ran. A suggestion to change the checklist's advice stays under **Proposal** until the user accepts it.

## Source and terms

This lightweight adaptation draws on DietrichGebert's [four Ponytail skills at revision 4b36f09](https://github.com/DietrichGebert/ponytail/tree/4b36f09c2754e7663f93afe1ee8b79b684e59356/skills), version 5.4.0, under the [author's MIT license](https://github.com/DietrichGebert/ponytail/blob/4b36f09c2754e7663f93afe1ee8b79b684e59356/LICENSE). The copyright and permission notice is included in `Experts/PONYTAIL-LICENSE.txt`. Keepmark retains its own MIT license.
