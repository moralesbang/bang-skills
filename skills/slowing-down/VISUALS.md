# Visuals

A visual for a decision shows **the difference** and leaves out everything the options share that isn't needed to place it.

| The options differ in | Draw |
|---|---|
| Steps or their order | Both flows aligned, the diverging step highlighted |
| Where something lives | A small map of the pieces that change |
| State after accepting | Before and after, side by side |
| Conditions | A decision tree whose leaves are the options |
| Interface | A sketch of each, side by side |

- Draw it with `mcp__visualize__show_widget`, calling `mcp__visualize__read_me` first.
- At most five boxes per option, in the same layout and order, labeled with the names from their project.
- Mark on the drawing what goes wrong and who notices.
- Use a stepper only when the user must follow a sequence one state at a time.
- Put the consequence of each option in the text under the drawing. The closing question still goes through `AskUserQuestion`: clicks in a widget only fill the message box.

For a decision that spans a whole architecture, offer `archify`.
