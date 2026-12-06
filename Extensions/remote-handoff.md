# Optional remote handoff

The starter works with one local folder. If you already use Grok Bot and T3 Code, you can design an adapter that lets you ask about the same decision from another device. This page describes the behavior of a proposed adapter. The download contains no live connection or hosted service.

| What the designer asks | Expected result |
| --- | --- |
| “Where did we land on the lamp?” | Read the project card. Return the accepted version, its reason and the pending question. |
| “Save the thought about a larger letter A for later.” | Save it as a suggestion on the project. |
| “Make the agreed correction to step 2.” | Identify the project and its artifact, then send the requested work to one T3 thread. |
| “Keep the printed part names.” | Add feedback to that same task and thread. |
| “Did my request go through?” | Look up the existing request and return its recorded status. A repeated delivery should reuse the original request. If delivery is uncertain, reconcile it before starting anything again. |

A private adapter needs its own host configuration, authorized access and a mapping from a project to its T3 thread. Its private delivery record and credentials stay outside the starter. If the host is offline, report the last confirmed state and when it was observed.

If two projects share a name, show their distinguishing details before acting. A delivery receipt should identify the project, the version the designer saw, and one request. After a lost response, look up that request. When feedback refers to an older version, show both versions and ask where the change belongs. A request accepted by a worker and a changed file inspected by the designer are different milestones.

T3 documents thread creation, sending and reading status. Grok Bot documents local computer access and its permissions. These are building blocks for an integration. Test the adapter separately in your own setup before treating a message as delivered. [T3 Code CLI](https://t3.codes/docs/cli) · [Grok Bot local permissions](https://docs.grok.com/grok-bot/security)
