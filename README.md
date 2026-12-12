# Keepmark

<picture><source media="(prefers-color-scheme: dark)" srcset="Assets/logo-light.svg"><img src="Assets/logo.svg" alt="" width="44" height="44"></picture>

**Give a teammate or a fresh AI chat the decisions you actually approved.**

Keepmark is one plain-Markdown decision card per project: the exact choice, the reason, what you ruled out and what is still open. It starts with one decision, keeps a short log as the project grows, and works in any AI chat or in Codex and Claude Code, with nothing to install.

[Start a decision for your project](Templates/decision.md) · [Explore the example decision](Work/lamp.md)

GitHub topics · [decision-log](https://github.com/topics/decision-log) · [markdown-template](https://github.com/topics/markdown-template) · [agents-md](https://github.com/topics/agents-md) · [product-design](https://github.com/topics/product-design)

## Who it’s for

Made by a product designer, for anything you design or build: a screen, an assembly leaflet, a 3D-printed part, a home server, a trip. Use it when a decision will outlast the conversation where you made it: you’ll come back after a break, hand the work to someone else, or need a “no” to stay a no. One person keeps the card current.

**When to skip it.** If the approved version and its reason are already easy to find in your team’s tracker, keep them there. If your decisions all concern one codebase, records kept beside the code may suit you better. If you need conversations captured automatically, a searchable archive of thousands of sources or formal approval permissions, choose a tool that provides those features.

## What you can do with it

- **Return after a break.** After a week on another project, you remember discussing three versions. Open the project’s card to find what still stands, what replaced an earlier try and the test you still need to run.
- **Hand off a review.** An engineer or collaborator asks what to build. Send the card with the approved changes and a link to the artifact. They can also see which alternative is still a proposal.
- **Keep a no.** You ruled out a $1,200 tool or a risky shortcut and know what would make you reconsider. Record it as an active `NO-BUY:` or `Boundary:` row with its reopen trigger so the idea does not creep back three months later. [See the 3D workshop card](Work/workshop.md).
- **Change or check code.** Ask for a fix, a review, a repository audit or help taking a task to a pull request. The [Engineering method](Experts/engineering.md) keeps the checks and permissions with the actual product. Reviews and audits return findings without editing files.
- **Check a promise against research.** A tooltip says “Undo anytime.” Your test covered the same session. Record that limit and check date under **Evidence**, then check whether undo still works after someone closes and reopens the file. [Try the UX Writing method](Experts/ux-writing.md#check-a-claim-against-sources).

```text
Artifact + under review
          |
     + evidence
          v
       Proposal
          |
     you approve
          v
  Decision + reason
          |
          v
    Next question
          |
    share one file
          v
Teammate or fresh AI chat
```

## Bring your own project

**Ordinary chat.** Copy the [blank card](Templates/decision.md) into a file named after your project. Fill in the artifact, what is under review and your next question. Paste it into the chat. When you accept a change, ask the chat to return the updated card with the exact choice, reason and date under **Decision** (and in the **Decision log** once you have two decisions), then save it over your file. Once the log is long, ask for only the new and changed rows. In a fresh chat, paste that saved file and ask **“What have I approved so far, why, and what is still open?”**

**File-aware assistant.** Download the ZIP from GitHub or clone the repo. Open the folder in Codex or Claude Code. Try **“Read AGENTS.md. Set up Checkout using this payment-status frame [paste frame link]. We’ve approved ‘Pending’ until the bank confirms the payment. The declined-payment message is still open.”** The [onboarding guide](skills/onboard-project/SKILL.md) creates a project page and a decision card, then links them from the [project map](Context/projects.md). Keep your existing product files where they are.

**Offline.** Open `reader.html` from the downloaded folder in a browser. Choose **Your first decision → Download blank card**. The reader shows both bundled examples and gives you an editable Markdown file.

## Where the files live

```text
keepmark/
|-- Templates/decision.md
|-- Context/projects.md
|-- Work/       decisions
|-- Product/    example file
|-- Knowledge/  source notes
|-- Experts/    example methods
|-- Extensions/ extra guides
|-- skills/onboard-project/
|-- tools/      reader builder
|-- AGENTS.md
`-- reader.html
```

The [extensions guide](Extensions/README.md) covers adding your own expert, splitting a card by area when it grows long, keeping private references outside the starter (none are included) and rebuilding the reader.

## Try it in two chats

In the fictional lamp project, step 2 of an assembly leaflet says “Turn the collar,” which could refer to either of two parts. “Lower collar” (D-01) changes meaning when the folded lamp is flipped. The [accepted instruction](Product/instruction.md#step-2) (D-02) uses the [printed parts key](Knowledge/parts.md): **“Turn the pivot collar (A) clockwise to lock the arm.”** Whether to label both collars on the drawing sits under **Proposal**.

1. Give the first chat a copy of the [lamp decision](Work/lamp.md). Say **“I’ve decided to label both collars A and B on the drawing. Add that as D-03 alongside D-02, update Decision, and keep the artwork and reader test under Next.”** In an ordinary chat, copy the updated card back into your file. In a file-aware assistant, check the saved Markdown.
2. Give a fresh chat that updated card, or open the same folder in your file-aware assistant (with `AGENTS.md`). Ask **“What decisions are active on the lamp leaflet, and what still needs doing?”** It should recover both active choices (D-02 and D-03) and leave both the artwork and the reader test open.

## Where it came from

I’m Matik ([Mateusz Kruhlik](https://mateuszkruhlik.com)), a product designer. Keepmark grew out of [Omni Brain](https://github.com/MateuszKruhlik/omni-brain/commit/e55c6cbb587af8416ac1e31c1bd7186cbf57f724), an earlier workspace I built to keep my project notes and methods together. I kept testing it in my private workshop on client work, studio projects and things I built for myself.

In April 2026, my Omni Brain workspace already had a [template for recording what I’d decided](https://github.com/MateuszKruhlik/omni-brain/blob/e55c6cbb587af8416ac1e31c1bd7186cbf57f724/docs/projects/example_project/decisions.md), why, and which alternatives I’d considered. That template grew into Keepmark’s decision card. Later, MEGA.dev influenced how I organized my workshop into three folders. Their public [Inbox filing example](https://github.com/MEGA-DOT-DEV/examples/blob/3f25bd5a0d0d8b4b08145ed5a9534683d08aeb82/examples/inbox-filing/README.md#L29-L32) shows the same split into `Context`, `Work`, and `Knowledge`.

By December 4, 2026, my workshop had a page for each of **57 projects**, [up from 42 in the index at the end of July](Assets/workshop-projects.svg). In **44 of those folders**, I kept a separate file for decisions; **34 of the 35** I actually used held more than one decision.

My private workshop also had its own phone connection so I could send feedback with my laptop shut. That remote setup is not built into Keepmark — though [an unbuilt adapter outline](Extensions/remote-handoff.md) is included if you want to design your own. What I kept in this standalone template is the piece I wanted in every project: one plain file showing what I approved and why.

### Influences and references

Keepmark grew out of a small set of public talks, guides and open skills that are worth reading and watching on their own.

**Working with AI agents and durable context**

- **Greg Róg and Adam Gospodarczyk** show how they keep decisions alongside open and completed tasks in a [product specification (in Polish, 20:58)](https://www.youtube.com/watch?v=3pSATWHe2W4&t=1258s).
- **Angie Jones** explains how she limits an agent’s access and uses tests and replays to check its work in [Building for Autonomy (12:38)](https://www.youtube.com/watch?v=cV4UX7yTIDg&t=758s). In Keepmark, you decide when a proposal becomes an approved decision.
- **Lauren Tan** — [pstack](https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack) and [AI Engineer talk](https://www.youtube.com/watch?v=O_zcc6Xl12g): scoped work ownership, fresh-context handoffs, independent verification and focused Grok Bot roles — ideas adapted in my private workshop and summarized in the [remote handoff outline](Extensions/remote-handoff.md).

**Craft, UX, UI and motion references used in this starter**

- **UX writing and copy** — [UX Writing by Christopher Greer](https://github.com/content-designer/ux-writing-skill/blob/98cacde4ba2dd10ed28df43a8d53eef1e321c539/SKILL.md) (MIT) and the UK Government Digital Service guides to [writing for user interfaces](https://www.gov.uk/service-manual/design/writing-for-user-interfaces) and [error messages](https://design-system.service.gov.uk/components/error-message/).
- **Usability and accessibility** — [UX Research by Califa](https://github.com/califa/skills/blob/80fc8d5ff60d4eaf5c8525548f6aa1d44c38f45a/skills/ux-research/SKILL.md) (MIT), the UK GDS guide to [moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) and the [W3C WCAG 2.2 guide to status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).
- **Interface craft and motion** — [Tactile Design by Kosta](https://github.com/kosta4a/tactile-design/blob/30495a2db7cb59a72bacea106118ffeab7af00d9/skills/tactile-design/SKILL.md) (MIT) for surfaces, hierarchy and controls, and [Review Animations by Emil Kowalski](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/review-animations/SKILL.md) (MIT) for purposeful motion and reduced motion. See [Extensions/README.md](Extensions/README.md) for license pins and how to use them.
