# Name recall in TinyStories-8M — run of 2026-12-08

Model: Josh's local copy of `roneneldan/TinyStories-8M` (`Function Learning/tiny_stories/grid_pile/runs/ts_match/baseline_model`, 19,702,528 parameters, 8 layers × 16 heads, width 256). CPU, float32, no sampling.
Text: the same 2,000-story `val_eval.txt` used for the ts_match run. Not trained on by this model's makers' description (validation split).

Behaviour: a story introduces a character with "named X" (X a single token, capitalised). At every later position where the next token is X, read the model's probability of X.

Scripts, in the order they ran: `names.py` (find cases), `mech.py` (behaviour, name swap, attention, direct push; its head-ablation part was cut off by a time limit), `abl.py` (head ablation, batched rerun), `follow.py` and `ov2.py` (follow-ups). Raw output: `mech_out.txt`, `abl_out.txt`, `follow_out.txt`.

Ablation means: replace one head's output with its average over every position of the 300 stories (mean-ablation). Control positions: every 5th position after the intro whose next token is not the name.
Head names: L7H7 = layer 7 (the last), head 7, counting from 0.
