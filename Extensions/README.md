# When you need more

The first project needs only the files supplied with the starter. Choose an extra method when you can name the decision it will help you make.

## Bring an existing project

Keep the starter beside the project you already use. Give the onboarding guide a link to one accepted decision and its artifact. For example, “Set up my Kiosk project using the pickup label we approved on 2 December. Keep the product files where they are and record what the English version still needs.” Its existing instructions stay with the product. A fresh chat can follow the decision back to its source.

Coming from [the first Omni Brain](https://github.com/MateuszKruhlik/omni-brain/tree/0774ca762df4ed77a5f4055cb0fd22e7970a80da/docs/projects/example_category/example_project)? Bring over the decisions that still stand from your old `decisions.md` as `Active` rows in the card’s **Decision log**. Check their current wording against the artifact, record why each still applies and link back to its history. Bring over a risk from `risks.md` only if it still affects the work — as a `Boundary:` row, a stale note under **Evidence**, or an unrun check under **Next**. You can try the new structure on one project while the rest stay where they are.

## When a card gets long

One card holds a lot cleanly: six fields at the top for the current focus, and the **Decision log** underneath for everything that still stands or was replaced. When the `Active` rows no longer fit comfortably on one screen, split the project **by area** into sibling cards such as `Work/workshop-cad.md` and `Work/workshop-hardware.md`, and link both from `Context/workshop.md`. Never split one project into a separate summary file plus a separate log file — that doubles every edit and invites drift between the two.

## Two ready-made design skills

The short methods in this starter are enough for the worked example. If your next project needs a reusable collection of patterns or a research plan, choose the skill for that decision.

| Your next task | Public skill | License at the reviewed revision |
| --- | --- | --- |
| Review several error messages, empty states or onboarding steps together. | [UX Writing, Christopher Greer](https://github.com/content-designer/ux-writing-skill/blob/98cacde4ba2dd10ed28df43a8d53eef1e321c539/SKILL.md) | [MIT, 98cacde](https://github.com/content-designer/ux-writing-skill/blob/98cacde4ba2dd10ed28df43a8d53eef1e321c539/LICENSE) |
| Write or review a plan for testing a design with people. | [UX Research, Califa](https://github.com/califa/skills/blob/80fc8d5ff60d4eaf5c8525548f6aa1d44c38f45a/skills/ux-research/SKILL.md) | [MIT, 80fc8d5](https://github.com/califa/skills/blob/80fc8d5ff60d4eaf5c8525548f6aa1d44c38f45a/LICENSE) |

Use the author’s public revision and read only the references your task calls for. Greer credits published books and design guidance as influences. The linked skill has its own MIT license. The books themselves are separate works. Keep the deciding product facts, the approved result and the unresolved question on your own project card.

## Add your own expert

Start with a decision you make repeatedly. Write one Markdown file in `Experts/` with four things: when to use it, which evidence to inspect, what to return, and where the method comes from. Link to it from the project page where it will help. The link gives the next chat a way to find it.

For example, ask: **“Create a payment-state copy reviewer for Checkout. Use our payment rules and the public error-message guide. Return the message, the action the customer can actually take, and the product fact behind each promise. Link the reviewer from my Checkout project.”**

Or outside software design: **“Create a 3D-print fit and tolerance reviewer for 3D workshop. Inspect nominal CAD dimensions, slicer clearance assumptions, material and caliper measurements on the physical test print. Return nominal vs measured dimensions, what is unmeasured, and the smallest check to run before reprinting. Link it from my 3D workshop project.”**

In a fresh chat, try the same difficult question with and without the method. Keep the expert if it improves a decision you really face.

## A visual or motion decision

These two optional skills are published by their authors under MIT. This starter links to the reviewed revisions. The linked repositories host the skill files.

| If you are deciding… | One method to try | Reviewed source and terms |
| --- | --- | --- |
| Can people distinguish the selected section of the reader on a small screen? | Tactile Design, by Kosta. Review hierarchy, surfaces and controls on a real screen. | [Skill at 30495a2](https://github.com/kosta4a/tactile-design/blob/30495a2db7cb59a72bacea106118ffeab7af00d9/skills/tactile-design/SKILL.md) · [MIT notice](https://github.com/kosta4a/tactile-design/blob/30495a2db7cb59a72bacea106118ffeab7af00d9/LICENSE) |
| Does motion in a working interface communicate a change and respect reduced motion? | Review Animations, by Emil Kowalski. Give it a specific interaction to review. | [Skill at f2a50de](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/review-animations/SKILL.md) · [MIT notice](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/LICENSE) |

Open one skill and try its method on your own file. If you choose to distribute a copy, take it from the pinned public repository, include the applicable copyright and license notice, and check any separately sourced assets. For the lamp’s wording and comprehension question, the starter already includes [UX Writing](../Experts/ux-writing.md) and [UX](../Experts/ux.md).

## Check an update

Ask your assistant to compare the pinned revision above with the author’s current revision. Limit the comparison to the selected skill, the references it actually uses and its license. Ask what changed for your task. Try the proposed version on the same small example. If you accept it, record the new pin and the reason. You can return to the previous revision from its link. The starter never needs to download a skill when you open it.

## Bring a book or your own knowledge

Start with one source that you are entitled to use and one question. Keep the original in a separate private folder outside the starter. Read the relevant passage yourself or use a local search tool you already trust. If your AI client sends context to an online service, check the provider’s rules and your permissions for the material before sharing an excerpt.

On your private project card, write the title, edition, section or page, your own takeaway and what it changes in the design. A method can suggest how to test the lamp drawing; evidence for what your readers actually did comes from your test. A source with no relevant passage is a valid result.

Try this with the included [lamp parts key](../Knowledge/parts.md). Find “shade collar” and read the row. Part B changes the shade angle. If someone proposes telling readers to turn B to lock the arm, you can now point them to the row for part A. A question about tightening torque stays open because the key gives no torque value.

A larger private library can later use retrieval-augmented generation (RAG). Your retriever picks relevant passages and your assistant uses them to answer the question. Keep originals, text extracts, search indexes and caches out of any shared demo or reader build.

If you connect a retriever, keep it on demand rather than mandatory for small edits: run it when you ask to check your sources, or let the assistant suggest a lookup in one line for a bigger decision. A lookup is done when each part of the decision rests on full passages, from more than one source where the library has them, with any limits or exceptions they state. An index or endnote page, or a passage cut off mid-thought, is a place to read next, not evidence. Cite each grounded recommendation inline with the title and exact locator from the retrieved result, distinguishing PDF pages from printed page numbers or using chapter and segment locators for reflowable books. Treat any recommendation without an inline citation as the assistant’s own judgment, and never cite a book or page from memory.

## Use another device

For a team that already runs Grok Bot and T3 Code, the [remote handoff outline](remote-handoff.md) shows what a separate adapter would need to do. The starter can also be used from two ordinary chats with access to the same folder.

## Refresh the example reader

The Markdown files are current as soon as you save them. To refresh the offline example snapshot, run `python3 tools/build_reader.py` from the starter folder on macOS or Linux with Python 3.9 or later. Open `reader.html` again. The builder includes the documents listed in `LIBRARY`, including the blank decision card and any edits you make to those source files. When sharing a reader, check those documents for anything meant to stay private. Projects that you add stay in their own Markdown files. Reading the supplied HTML requires only a browser.
