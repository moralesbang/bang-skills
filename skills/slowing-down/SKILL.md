---
name: slowing-down
description: Unblock a pending decision the user doesn't understand yet. Use when the user is confused about what they're being asked to choose or approve ("no entiendo qué me preguntas", "explícame antes de aceptar"), or gives a rushed yes to something hard to undo.
argument-hint: "[what is unclear]"
---

# Slowing down

The user is about to accept something they haven't understood. Get them to an **informed yes or no** on one pending decision. They are rushed, so every sentence has to earn its reading, and a clear explanation that oversells certainty does more harm than a confusing one.

A yes to something easy to undo is already an answer: respect it and continue the original task without the steps below. Otherwise the decision stays theirs: until they answer the closing question, work read-only: inspect, explain, ask.

## 1. Find the decision and the blocker

Locate the pending question, plan, permission, or proposal in the conversation; when several are pending, take the one the others depend on. Then name the **blocker**: what keeps this person from deciding, judged from their own words and the argument. If the request is too bare to tell, assume they can't see the consequence of accepting.

Verify what the decision rests on before explaining it. Read the files, state, or output that would show whether the claim holds and whether the action can be undone. Label whatever you couldn't check as unverified.

Done when you can finish both sentences: "They are deciding whether ___" and "They can't decide yet because ___".

## 2. Explain with one device

The first sentence says what they are deciding and what happens if they accept; corrections to what you said earlier come after it.

First check whether the options differ in **order, connections, or location**. If they do, the device is a drawing: read [`VISUALS.md`](VISUALS.md) and render it. A table can't show those differences. Otherwise, use the single device that matches the blocker:

| Blocker | Device |
|---|---|
| A term | One example using their own files or data |
| How something works | The literal mechanism, then an analogy and where it breaks |
| Options differ in cost or risk | What each gains and costs, and what they'd have to care about most to choose it |
| Several questions at once | The first one only, if later ones depend on it; otherwise a batch |
| A proposal that bundles several changes | Two to four parts they can approve separately, grouped by what breaks if they fail, with what must happen before what |
| A mistaken belief | One concrete case where it fails; if your earlier explanation caused it, where that explanation breaks |
| A claim with no evidence | What you verified, what is assumed |
| Whether it can be undone | Before and after, from the real state |
| Lost the thread | Where we were, what changed, what's left to decide |
| Doesn't know what to ask | The two or three doubts that would change the answer |
| A rushed yes to something hard to undo | The concrete loss; the closing question makes them weigh it |

Present the options neutrally: a recommendation reads as the correct answer, and a rushed person takes it instead of deciding. Give the criterion ("choose A if you care most about X, B if Y") and state known failures as facts. Name your own pick only if they ask for it.

Keep it to one screen, one idea per block. Short still means complete: keep every risk, condition, number, and option that could change the answer.

## 3. Hand the decision back

End with `AskUserQuestion`, after the explanation:

- One question, or a batch when they're independent. Parts of a bundle go in one `multiSelect` question that lists them all.
- Each label names the action they would be choosing, and nothing else. This overrides the tool's "(Recommended)" suffix and recommended-first order. List options in the order they were first proposed.
- Each option's description says what happens if they pick it.
- The last option is "Todavía no me queda claro", in the user's language.

If they pick that one, switch to a different device. Done when they choose an option that names its consequence. For something irreversible, a vague "ok" leaves the decision pending.
