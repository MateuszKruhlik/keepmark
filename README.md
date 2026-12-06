# Carrycard

<picture><source media="(prefers-color-scheme: dark)" srcset="Assets/logo-light.svg"><img src="Assets/logo.svg" alt="" width="44" height="44"></picture>

**Give a teammate or a fresh AI chat the design decision you actually approved.**

Carrycard is a plain-Markdown decision log template for product designers and UX writers. Each project has one editable card with the exact choice, the reason behind it, a link to the artifact and the next open question.

[Start a decision for your project](Templates/decision.md) · [Explore the example decision](Work/lamp.md)

GitHub topics · [product-design](https://github.com/topics/product-design) · [decision-log](https://github.com/topics/decision-log) · [ux-writing](https://github.com/topics/ux-writing) · [markdown-template](https://github.com/topics/markdown-template)

## Who it’s for

Use it if you own a design decision that will outlast the conversation where you made it. A solo designer can return to it between client projects. A designer and writer can use the same record when a decision passes between them. One person needs to update the file when the choice changes.

**When to skip it.** If the approved version, rationale and open question are already easy to find in your team’s tracker, keep them there. If you need conversations captured automatically, a searchable archive of thousands of sources or formal approval permissions, choose a tool that provides those features.

## What you can do with it

- **Return after a break.** After a week on another project, you remember discussing three versions. Open the project’s card to find the one you picked and the test you still need to run.
- **Hand off a review.** An engineer asks what to implement. Send the card with the approved change and its link to the artifact. The engineer can also see which alternative is still a proposal.
- **Check a promise against research.** A tooltip says “Undo anytime.” Your test covered the same session. Record that limit under **Evidence** and check whether undo still works after someone closes and reopens the file. [Try the UX Writing method](Experts/ux-writing.md#check-a-claim-against-sources).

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

**Ordinary chat.** Copy the [blank card](Templates/decision.md) into a file named after your project. Fill in the artifact, the words or behavior under review and your next question. Paste it into the chat. When you accept a change, ask the chat to return the updated card with the exact choice and reason under **Decision**, then save it over your file. In a fresh chat, paste that saved file and ask **“What have I approved so far, why, and what is still open?”**

**File-aware assistant.** Download the ZIP from GitHub or clone the repo. Open the folder in Codex or Claude Code. Try **“Read AGENTS.md. Set up Checkout using this payment-status frame [paste frame link]. We’ve approved ‘Pending’ until the bank confirms the payment. The declined-payment message is still open.”** The [onboarding guide](skills/onboard-project/SKILL.md) creates a project page and a decision card, then links them from the [project map](Context/projects.md). Keep your existing product files where they are.

**Offline.** Open `reader.html` from the downloaded folder in a browser. Choose **Your first design decision → Download blank card**. The reader shows the bundled example and gives you an editable Markdown file.

## Where the files live

```text
carrycard/
|-- Templates/decision.md
|-- Context/projects.md
|-- Work/       decisions
|-- Product/    example file
|-- Knowledge/  source notes
|-- Experts/    UX methods
|-- Extensions/ extra guides
|-- skills/onboard-project/
|-- tools/      reader builder
|-- AGENTS.md
`-- reader.html
```

The [extensions guide](Extensions/README.md) covers adding your own expert, keeping private references outside the starter (none are included) and rebuilding the reader.

## Try it in two chats

In the fictional lamp project, step 2 of an assembly leaflet says “Turn the collar,” which could refer to either of two parts. “Lower collar” changes meaning when the folded lamp is flipped. The [accepted instruction](Product/instruction.md#step-2) uses the [printed parts key](Knowledge/parts.md): **“Turn the pivot collar (A) clockwise to lock the arm.”** Whether to label both collars on the drawing sits under **Proposal**.

1. Give the first chat a copy of the [lamp decision](Work/lamp.md). Say **“I’ve decided to label both collars A and B on the drawing. Add that to Decision alongside the step 2 wording, and keep the artwork and reader test under Next.”** In an ordinary chat, copy the updated card back into your file. In a file-aware assistant, check the saved Markdown.
2. Give a fresh chat that updated card, or open the same folder in your file-aware assistant (with `AGENTS.md`). Ask **“What did we decide about the drawing, and what still needs doing?”** It should recover your approved choice and leave both the artwork and the reader test open.

## Where it came from

I’m Matik (Mateusz Kruhlik), a product designer. Carrycard grew out of Omni Brain, an earlier workspace I built to keep my project notes and methods together. I kept testing it in my private workshop on client work, studio projects and things I built for myself.

The [first Omni Brain commit](https://github.com/MateuszKruhlik/omni-brain/commit/e55c6cbb587af8416ac1e31c1bd7186cbf57f724) dates to April 2026. By December 4, 2026, my workshop had a page for each of **57 projects**, [up from 42 in the index at the end of July](Assets/workshop-projects.svg). In **44 of those folders**, I kept a separate file for decisions.

My private workshop also had its own phone connection so I could send feedback with my laptop shut. That remote setup is not built into Carrycard — though [an unbuilt adapter outline](Extensions/remote-handoff.md) is included if you want to design your own. What I carried into this standalone template is the piece I wanted in every project: one plain file showing what I approved and why.

### Influences

Two public conversations that informed that work are [Greg Róg and Adam Gospodarczyk on product documentation and agent autonomy (in Polish)](https://www.youtube.com/watch?v=3pSATWHe2W4) and [Angie Jones on context, access and feedback](https://www.youtube.com/watch?v=cV4UX7yTIDg).
