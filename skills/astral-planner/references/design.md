# Design as an implementation input

Put editable sources, exports and assets under the resolved design directory (`docs/design/` by default). Use a workstream folder once it has files. Link each hosted editable source; a PNG export is not the editable design. Record provenance and regeneration steps for committed exports: export settings and font and asset sources.

Record concrete behavior in `implementation.md` inside that directory. Cover what design tools cannot express: responsive transitions, keyboard and focus behavior, interactive states, motion, accessibility and rendering limits. Give each behavior:

- Requirement link and design source or frame.
- Intended states and transitions.
- The tool limitation and the implementation rule.
- A link to the proof-of-concept brief (`references/proof-of-concept.md`) and its evidence when an experiment informs the behavior.
- Approval and verification as separate fields.

Write requirements from this project and leave generic frontend advice out. Treat a tool limitation as a constraint to investigate until the owner approves a decision. Keep maintained implementation code in its component. A prototype proves only the behavior it exercised.
