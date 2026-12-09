# NOTES

## 2026-10-18

**Checked**
- Folder listing. No `NOTES.md` existed before this entry; this file starts here.
- `ROPEU_Core_Corpus_v1_1.md` (402 lines), searched for persist / adaptive / earth / ground / logic. Read the closing summary (line 402), the memory definition (line 313), and the logic section (lines 123–142).
- No training data, ledger, or zip contents opened this session.

**Found**
- Josh stated, informally: we're made of logic; the goal is to do logic; the premise "do you want to persist?" is the ground wire; the best target you can't see past is adaptive Earth.
- Against the corpus: "the controller is inside reality" (line 402) and "verification closes only the part of the loop that adequate coupling can reach" match "a target you can't see past." "The controller adapts as well as learns" matches "adaptive."
- One conflict with the corpus wording: the corpus treats logic as what governs valid movement through the loop (line 125), not what the controller is made of. Recorded as a wording conflict, not a resolved disagreement.

**Failed**
- No data was examined; nothing here is a finding about training.
- As stated, "adaptive Earth is the target you can't see past" is close to the corpus definition of reality, so it may be true by definition rather than testable. I could not name a clean refuting observation for the general statement.
- "Persist" is ambiguous between persistence of the organism/coupling and persistence of the current model. The second reading conflicts with "do not build a case." Not settled this session.

**Would kill it**
- Narrow, testable version only (Claude's proposal, not Josh's claim): if the persistence premise maps to "owned progress," then a floor that rises only while effort is being spent to hold it, and falls back within ~3 weeks of ordinary training, refutes "owned" for that block. Check at the next block review against the floor readout; no date set by Josh.

### 2026-10-18, addendum (same session)

**Checked**
- Josh's clarification: "made of logic because a computer is a logic gate."

**Found**
- At the hardware level a computer is built from logic gates, so for a computer "made of logic" is literal. The gates are physical: matter arranged so that its state switches according to a rule.

**Failed**
- Claude was wrong in the entry above to record "made of logic" as a conflict with the corpus. Superseded on 2026-10-18 by this clarification. The original line stays as it was written.
- Still open: what the tripod, ground wire and adapter boards physically do in the build. The "ground wire" reading in the entry above is unconfirmed.

**Would kill it**
- No new claim added.

### 2026-10-18, addendum 2 — Experiment 1

**Checked**
- Wrote `experiments/exp1/PREREGISTRATION.md` (predictions, frozen items, definitions), committed in 6d15926 before any model was run.
- Wrote `experiments/exp1/run_exp1.py`. Ran its self-test on a 4-layer randomly initialized GPT-2-shaped model: the rank-one edit, the transposed weight layout, the injection hook and the least-squares fit all reproduce the requested change to within a relative error of about 2e-7.

**Found**
- The code's arithmetic does what the protocol says. That is a check of the mechanics, not a result about learning. The random model has no knowledge to test.

**Failed**
- Experiment 1 was not executed. huggingface.co is refused by this environment's network policy, so the GPT-2 weights and the WikiText regression set cannot be downloaded. No GPT-2 numbers exist.
- The ledger event types the protocol names (edge_candidate, probe_nomination, probe_return, retention_check) do not appear anywhere in this folder's ledger code or documents. The ledger core accepts any event_type string, so the names can be used, but nothing here defines their schema.

**Would kill it**
- No claim added. The six predictions stand open in the preregistration; they get settled on the first run.

## 2026-10-20

**Checked**
- Four documents Josh uploaded, read in full: Convergence Map round 1 (21 links, 77 rows), round 2 (74 rows), "Re-Walked" (C loop C1–C10 plus the 21 links), and a ChatGPT rescoring against a 19-link version dated 19 Oct 2026. The 19-link text itself was not among the uploads.
- None of the cited primary sources were opened by Claude. Every source claim below is the documents' claim, not something Claude checked.

**Found**
- "Ground wire" is the name of the whole chain, and link 4 of the 21-link version reads "Choosing to persist hooks up the ground wire." So the 18 Oct reading of the phrase matches the documents. The tripod and adapter boards appear in none of the four documents.
- Where Experiment 1 sits, in the documents' own terms: it tests only the write-back step, C7 (a link moves into the parallel loop) / L11–L13 (weights × state, a confirmed shortfall as the target, a step small enough to undo). The correction is supplied by hand, so C4–C6 (error on the error, finding the link, routing effort) are not tested. "Re-Walked" says Daw, Niv & Dayan 2005 explicitly leave this write-back step unmodelled.

**Failed**
- The rankings cannot be compared across documents. Friston is 2.5/21 (11.9%) in round 1 and 4.0/19 (21.1%) in the ChatGPT rescore, both called "strict." That is a different chain, a different rubric and a different scorer, so by the instrument rule these are not the same measurement. The ChatGPT document calls its result "materially stronger" by comparing across them.
- All scoring was done by one model per document, and the target chain was scored by Josh himself (21/21). No inter-rater agreement exists. The ChatGPT document says so in its last section and proposes blind coders; no blind coding has been done.
- The ChatGPT document contains 32 unresolved citation markers ("citeturn22view…"). Its sources cannot be traced from the file.
- The originality argument ("the best single predecessor covers 23.7%, the union covers 55.3%, and the gap is where the synthesis lives") has no control. Any long chain of clauses drawn from many fields, written by one person and scored against specialists, would likely show the same gap. As it stands, the metric cannot tell an original synthesis from an arbitrary concatenation.
- The packaging in the ChatGPT document ("unusually clear," "warrant taking the work seriously") runs hotter than its checks, which by its own account were a screening rescore for most rows.

**Would kill it** (Claude's proposal, not Josh's claim)
- Claim under test: the union-vs-best-single gap measures originality. Refutation: write a control chain of comparable length (for example Beer's Viable System Model, or a deliberately arbitrary 19-clause mix across fields), score it with the same rubric and a different scorer, and find that its best predecessor also covers under about 25%. Check date: not set. Josh decides whether to run it.

## 2026-10-28

**Checked**
- Josh's three physics problems, saved verbatim to `problems/quantum_three.md`. Checked against Claude's background knowledge only. No papers were fetched or opened this session.

**Found**
- All three are recognised open problems, stated accurately: (1) the measurement problem, (2) the probability problem in Many Worlds, (3) Penrose's gravity-and-superposition problem.
- (2) bundles two problems: what probability means when everything happens (the "incoherence" problem) and why the odds follow the Born rule. Attempted derivations exist (Deutsch–Wallace decision theory, Zurek's envariance, Sebens–Carroll self-locating uncertainty). They remain disputed.
- (3) Penrose (1996) proposed that a mass in two places collapses on its own, after a time set by the gravitational self-energy of the difference between the two positions (the Diósi–Penrose model).

**Failed**
- Wall on (3), from memory and not re-checked this session: an underground experiment at Gran Sasso (Donadi et al., *Nature Physics* 2021) looked for the faint radiation that the simplest, parameter-free Diósi–Penrose model predicts and ruled that version out. Versions with an added free parameter survive. Verify before citing.
- Wall on (1): decoherence explains why interference disappears for large objects. It does not pick out which single outcome occurs, so it does not close (1) on its own. Recorded so it doesn't get offered as a solution later.
- Conflict with the 18 Oct image ("massive things are the gates"): that picture takes a side on (1) and (3), namely that mass is where the record gets made. That is Penrose's side, and its simplest testable form is the one the Gran Sasso result constrains.

**Would kill it**
- No claim added by Josh. If the "mass is the gate" position gets written up as a claim, then a confirmed observation of a mass large enough to matter gravitationally held in superposition past the Diósi–Penrose time would refute it. Proposed tests of gravity-mediated entanglement (Bose et al. 2017; Marletto & Vedral 2017) are aimed at that regime. No date: those experiments have not been done.

## 2026-12-01

**Checked**
- A section-rewrite prompt Josh pasted (from another assistant), against the chain skill's rules. Recomputed every unit cell in its electromagnetism list by hand from the defining formulas (F = qvB, V = L·dI/dt, V = IR, V = Q/C, SI units of μ0 and ε0).
- Tried to read the OpenStax University Physics Vol 2 licence page. The fetch failed: openstax.org is not reachable from this environment.

**Found**
- All eight cells in the pasted list are correct: electric field kg·m/s², voltage kg·m²/s², magnetic field kg/s, inductance kg·m², resistance kg·m²/s, inverse capacitance kg·m²/s², μ0 kg·m, 1/ε0 kg·m³/s². c = √((1/ε0)/μ0) lands on m/s and Z0 = √((1/ε0)·μ0) lands on kg·m²/s, the resistance cell. No swapped roles.
- μ0 is inductance per metre and 1/ε0 is inverse capacitance times a metre, so the medium's pair sits on the same L / 1-over-C ladder, two second-moves apart, shifted by metres.
- Rewrote the prompt in the chain's terms: `pile/section_prompt.md`. Added lines are marked.

**Failed**
- The licence claim (older copies attribution-only, current preface adding non-commercial and share-alike) is unverified. Claude could not open the page.
- The two moves (multiply by a metre, divide by a second) cannot reach any cell with a metre underneath. The prompt's own unit-writing example, kg/(m·s²), is such a cell. In a current-and-resistance chapter that puts carrier density (count per m³), current density (count per m²·s), pressure and energy density outside the grid as written.
- Current, 1/s, contains no kg, so "every quantity is a cell reached from kg" does not hold for bare counts and count rates.
- Temperature has no cell. The resistance chapter's temperature coefficient will not translate without a new constant, which the prompt forbids.
- The chain skill's Return Lens defines voltage as h times a return rate per charge. The pasted prompt bans Planck's constant. The two give voltage two definitions. Not resolved; the rewrite keeps the kilogram-zone version because that is what Josh pasted.
- "@Study" in Josh's message did not resolve to any file or folder in this repository.

**Would kill it**
- No claim added. The prompt has not been run. The first section's "did not translate" list is the check on whether the three predicted misses above (metre underneath, bare counts, temperature) actually show up.

### 2026-12-01, addendum — handoff review and first section

**Checked**
- The "IBK and Return Framework" handoff Josh pasted (from another assistant), sections 3–14: every formula re-derived by hand. The grid image "Momentum at the centre" compared cell by cell against the handoff's table.
- OpenStax University Physics Vol 2 source: cloned openstax/osbooks-university-physics-bundle at commit 2300d5b (8 Sep 2026). Read LICENSE, the Volume 2 collection file, and module m58412 (5.1 Electric Charge) in full.
- Wrote `pile/openstax_up2/` (SOURCE.md, 05.1_electric_charge.md, check_05_1.py). Checker ran: 9 of 9 answers reproduce.

**Found**
- No formula errors in the handoff. Verified: the four SI constants; I = Z0/ω0, B = bZ0, K = Z0·ω0; z² + bz + 1; Z/Z0 = b + i(r − 1/r) = b + 2i·sinh(ln r); half-power results ω2 − ω1 = B/I and ω1·ω2 = K/I; b = 2ζ = 1/Q = Δω/ω0; the two-mass modes; e²L, e²R, e²/C landing on kg·m², kg·m²/s, kg·m²/s²; e²·Zvac = 2αh; the changing-stiffness energy term ½·K̇·x².
- Licence in the source repository is CC BY-NC-SA 4.0 (attribution, non-commercial, share-alike).
- Section 5.1 contains no equation of motion. No IBK correspondence exists there and none was forced.

**Failed**
- "Everything should fit on this grid" does not hold for the first section taken strictly. Charge is a count, and every grid cell carries kg, so charge, current, bare length and bare time have no cell.
- The grid image mislabels six cells. Force density / pressure gradient is kg/(m²·s²), not the m⁻³ cell. Pressure rate is kg/(m·s³), the same cell as power density, not the m⁻² cell. "Force rate density", "momentum flow" at kg·m³/s, "force moment density" at kg·m³/s² and "power per length in volume" do not match those addresses. The image also reads m² as "two metres" and describes pressure gradient as "per area". The handoff's table marks these cells "address only", which is the correct treatment.
- Three sources disagree on Planck's constant: the earlier section prompt bans it, Josh said the learner stays above quantum, and the handoff lists h as an anchor and uses it in section 13. The chain skill's Return Lens also defines voltage with h. Not resolved.
- The handoff's link format has 14 fields; the chain skill's has 6. The draft uses the 14-field one and keeps the skill's rule of leaving a field out rather than inventing it.
- Two textbook problems in 5.1 need constants outside the anchors (electron mass; copper's atomic mass and atoms per mole). Left out.
- Five of eight draft episodes test only a unit conversion, because the coulomb is defined by e.
- The handoff itself was not saved to the repository. A later session will not have it unless Josh adds the file.
- Josh's episode format has still not been supplied. Episodes are in an interim table.

**Would kill it**
- No claim added. Draft links carry their own "breaks if" lines where a real measurement could show one.

## 2026-12-08

**Checked**
- Josh's ask: "Interrogate tiny stories and try and find the mechanism." Read as: take a TinyStories model, pick one thing it does reliably, and find which parts of it do the work. No "tiny stories" material exists in this repository; the model and text came from Josh's Mac (`Documents/Function Learning/tiny_stories/`).
- Model: his local copy of TinyStories-8M (19,702,528 parameters; 8 layers, 16 attention heads each, width 256). Text: his 2,000-story `val_eval.txt` from the ts_match run.
- Behaviour picked by Claude, not by Josh: recalling a character's name. A story says "named X"; at every later spot where the next word is X, read the model's probability of X. 764 of 2,000 stories have a single-token "named X"; 111 distinct names; the first 300 of those stories gave 1,377 cases.
- Scripts and raw output: `experiments/tinystories_names/`.

**Found** (one model, one behaviour, 300 stories)
- Behaviour: the name is the model's top guess in 74.3% of the 1,377 cases (mean log-probability −0.857 nats; other next tokens in the same stories average −1.30).
- It reads the name from the story, not from habit. Swapping the intro name for another name from the list, everywhere before the point: the new name gets −1.72, the old name −8.90, and the new name is top guess in 51.1%.
- One head does most of it: layer 7 (the last), head 7. Replacing only its output with its average drops the name from −0.857 to −3.73 (top guess 74.3% → 19.8%). Other next words in the same stories move by −0.06. The median head moves the name by −0.013. Five random sets of 4 heads moved the name between −0.14 and +0.14.
- What that head does, step by step, as far as checked:
  1. Where it looks: when the name is next, 64% of its attention sits on earlier copies of the name; at other positions 11% (100 stories, 479 and 16,582 positions). Its single most-attended token was the name in 433 of 479 cases.
  2. What it carries: what it reads at the name's position, sent through it alone, makes that exact name the top word out of 50,257 in 161 of 166 stories. Its output pushes the name logit about ten times harder than any other head's (0.571 against ≤0.055, unscaled units).
  3. So: initial condition, the name sits at an earlier position; transfer, head 7.7 attends there and copies its identity forward; final condition, the name is the top prediction.
- A second head, layer 5 head 7, helps: removing it drops the name by 0.76 and other words by 0.03. It does not copy the name itself (it pushes the name toward the bottom, rank 49,973). Removing it lowers head 7.7's attention on the name from 0.64 to 0.54. So part of its effect runs through aiming head 7.7.
- Removing both: name −3.86 from baseline, top guess 8.6%.

**Failed**
- The first full run hit a 10-minute time limit before the ablation step. Rerun batched; the batched baseline matched the unbatched one to three decimals (−0.857), so the rerun measures the same thing. The control average differs (−1.301 vs −1.322) because the rerun used every 5th control position.
- Head 7.7 does not copy from the raw word table: sending a name's starting embedding through it gives the right name only 6% of the time (14% among the 111 names). It copies from what earlier layers have built at that position. Which earlier layers build that is not checked.
- Layer 5 head 7: the attention shift (0.64 → 0.54) looks too small to explain its whole 0.76 effect. The rest of what it does is open.
- Past the top two heads, removals stop being specific to names. Removing the top 16 together takes the name to −6.14 (top guess 2.5%), still well above a uniform guess over 50,257 words (−10.8), but other words also fall by −1.17. What carries the remaining name signal is not separated.
- Three heads raise the name when removed (layer 4 head 0 +0.18, layer 7 head 12 +0.12, layer 6 head 2 +0.08). Not examined.
- Mean-ablation is one choice. Zeroing or swapping from another story could give other sizes. Not run.
- The swap test leaves the new name as top guess only 51% of the time, against 74% for the real name. The model's prior about which names go with which story words still counts for something. Not measured further.
- Units: nothing here lands on the kg/m/s ladder. Under the chain skill's admission rule this does not go in as a chain link. It is recorded as a run.
- Only one model size. The 33M model and Josh's bridge checkpoints were not tested.
- Josh's project rule asks for a terminal shortcut in `~/.local/bin` for anything pointed to. This session could reach only `~/Documents` on the Mac, so no shortcut was made.

**Would kill it**
- Claim: in TinyStories-8M, name recall runs mainly through one last-layer head (7.7) that attends to earlier copies of the name and copies it.
  Refuted if, on a different set of 300 validation stories (e.g. the next 300 with "named X"), removing head 7.7 alone drops the name's log-probability by less than half of the 2.87 measured here, or another head's single removal matches it. Check: next session that touches this model.
- Claim: head 7.7 copies what is at the name's position.
  Refuted if patching the name position's layer-7 input from a story with a different name does not make head 7.7 push that different name. Not yet run. Check: same session as above.

## 2026-12-09

**Checked**
- Josh's ask: "Go on Archive and Huggins and try and find any mechanisms on compression, decompression, smaller models, and efficiency." Read as arXiv and Hugging Face.
- Neither site is reachable from the cloud machine directly (proxy refuses arxiv.org, export.arxiv.org, huggingface.co). Used web search, then fetched each paper's arXiv or ar5iv page through the page-fetch tool. That tool hands back a summary written by a smaller model, not the page itself; several came from stored copies dated Oct–Dec 2026.
- Ten papers read this way: Delétang et al. 2023 (2309.10668); Elhage et al. 2022 (2209.10652, transformer-circuits page); Bricken et al. 2023 (Towards Monosemanticity, transformer-circuits page); Cunningham et al. 2023 (2309.08600); Dettmers et al. 2022 (2208.07339); Yu et al. 2024 (2411.07191v2); Frankle & Carbin 2018/19 (1803.03635); Hinton, Vinyals & Dean 2015 (1503.02531); Sanh et al. 2019 (1910.01108); Hoffmann et al. 2022 (2203.15556); Gromov et al. 2024 (2403.17887); Eldan & Li 2023 (2305.07759); Korznikov, Dontsov & Tutubalina (2610.19907, date not on the page). Nanda et al. 2023 (2301.05217) read as summary only.

**Found** (what each paper measured, as the fetched summaries report it)
- Prediction is compression. Delétang 2023: Chinchilla 70B, trained mostly on text, used as an arithmetic coder, compresses ImageNet patches to 43.4% of raw size (PNG 58.5%) and LibriSpeech audio to 16.4% (FLAC 30.3%). Josh's ts_match prompt already scores in bits per byte; that number is a compression rate on the same footing.
- Packing (compression inside a model). Elhage 2022, toy model x' = ReLU(WᵀWx + b), 20 features into 5 dimensions: dense features → keeps the top 5, like PCA. As features get rarer, it stores more features than dimensions. The linear version never does this; the ReLU plus a negative bias cuts off the cross-talk. The switch between not-stored / packed / own-dimension is sharp (first-order). Packed features settle at fixed shares of a dimension: 1/2 (opposite pairs), 2/3, 2/5 (pentagon), 3/4, 3/8.
- Unpacking (decompression). Bricken 2023: a one-layer transformer with 512 MLP neurons; a sparse autoencoder with 4,096 features recovers 79% of the MLP's loss reduction, 131,072 features recover 94.5%. Median human interpretability score 0 for neurons, 12 for features. Cunningham 2023: same method on language models; features locate the cause of a behaviour (indirect-object task) more finely than earlier splits. Korznikov (TinyStories, 5 layers): forcing only K of N MLP neurons to fire gives readable neurons (0.866 vs 0.605 auto-score); squeezing that into a dense model makes each dense neuron mix about 150 sparse ones.
- Where small models break. Dettmers 2022: from about 6.7B parameters, a few hidden dimensions (6 in the 6.7B model, about 0.1% of dimensions) carry values up to 20× the rest. Zeroing them raises perplexity 600–1000%; zeroing random dimensions changes it about 0.1%. Yu 2024, Llama-7B: one weight (layer 2, mlp.down_proj [3968, 7003]) removed → Wikitext-2 perplexity 5.67 → 1211; zero-shot accuracy 70.1 → 35.1. Removing the next ~7,000 largest weights but keeping that one: 69.2. It works by making one very large activation that rides the skip connections; without it, stopwords gain ("." about 5×). Putting the large activation back recovers only 49.9.
- Smaller with little loss. Frankle & Carbin: subnetworks under 10–20% of original size, reset to their starting weights, train to the same test accuracy (MNIST, CIFAR10). Gromov 2024: up to half the layers removed from some open models with little loss on question-answering, after a small repair fine-tune; layers picked by how similar their input and output are. Sanh 2019 (DistilBERT): 40% smaller, 97% of the scores, 60% faster.
- Why a teacher helps. Hinton 2015: softened outputs carry how wrong answers relate. Speech, 3% of the data: hard labels 44.5% test frame accuracy, soft labels 57.0%, full-data model 58.9%. MNIST with every 3 removed from the student's data: after one bias shift, 98.6% of test 3s correct.
- Efficiency of the budget. Hoffmann 2022: over 400 models, 70M–16B parameters, 5–500B tokens. Model size and tokens should grow together, about 20 tokens per parameter. Chinchilla 70B on 1.4T tokens beat Gopher 280B on 300B tokens, with the same compute.
- Grokking. Nanda 2023 (summary only): a small transformer on modular addition memorises, then builds a Fourier-rotation circuit, then removes the memorising parts. The sudden jump in test accuracy sits on gradual internal change.

**Failed**
- arXiv and Hugging Face themselves were not reached. Every number above passed through a summarising tool; none was read off a PDF table by Claude. Any number used in a document should be checked against the PDF first.
- Nothing specific to Hugging Face turned up beyond its mirror pages for the same arXiv papers. No model cards were read.
- The Korznikov paper's date and venue are not confirmed. The Bricken page was read up to 100,000 of 120,000 characters; Dettmers and Hoffmann pages likewise only partly read.
- The fetched Hoffmann page's own table gives 175B → 3.7T tokens while its text says 4.2T. Not resolved.
- "Decompression" has no single standard meaning here. Read as unpacking packed features (sparse autoencoders). That reading is Claude's.
- None of these quantities land on the kg/m/s ladder (bits, perplexity, accuracy). Under the chain's units rule none is admitted as a link. Logged as reading.
- Link to the 2026-12-08 run is a resemblance only: head 7.7 in TinyStories-8M copies cleanly only from the processed name position, not from the raw word, which is what a packed (superposed) layer would look like. Not tested; crossed off as a mechanism claim.

**Would kill it**
- No claim added. The one checkable link to Josh's work: if his ts_match small-vocabulary model is compared against TinyStories-8M in bits per byte, that number and Delétang's compression rates are the same kind of measurement. Nothing to refute until that run reports.
