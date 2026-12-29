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

## 2026-12-29

**Checked**
- Josh's base as he printed it into the project chat today: 31 signed lines, plus the pending steps. Looked only for measurements the signed steps lean on.
- Sources read through a web reader that summarises pages, not from the scans themselves: Evenson et al., Applied Physics Letters 22, 192 (1973), which restates the 1972 frequency, wavelength and speed; Rosa and Dorsey 1907; the GW170817 abstract; Millikan 1916. The 1972 Physical Review Letters paper itself could not be read: its page came back with the numbers missing.
- Arithmetic recomputed: 1 product, its error, and its distance from the 1983 value.

**Found**
- 88.376181627 THz x 3.392231376 micrometres = 299,792,456.2 m/s. The stated errors (50 kHz and 0.012 picometres) combine to 1.07 m/s, against the published 1.1. Nearly all of it is the ruler side (1.06), not the clock side (0.17).
- The 1983 value is 1.8 m/s higher, 1.6 times the published error. With the wavelength recommended in 1973 (3.39223140 micrometres) the same frequency gives 299,792,458.3.
- Rosa and Dorsey's own figure is 299,710 km/s, good to about 30 km/s apart from the international ohm. The 299,788 figure is a later correction.

**Failed**
- One laser gives the speed of that light. It does not by itself show a floor shared by every connection, which is how signed F3 words it ("the product is the floor"). That needs other frequencies and GW170817 beside it.
- Signed step 5 says the light/gravity speed difference is under 1e-15. The published range is -3e-15 to +7e-16, so one side is three times wider than the base says.
- Signed step 15 gives Davisson-Germer as 0.167 nm. That is the predicted wavelength at 54 V. From a 0.215 nm spacing and a 50 degree peak (both from memory, not re-read) the measured one is 0.165 nm.
- Signed step 12 puts the modern slope, 4.136e-15, beside Millikan 1916. His sodium slope was 4.128e-15, with about 0.5 percent error.
- Evenson's full figures are in pending F3a, not in a signed step.
- Not checked against a source: the Coulomb inverse-square figure (~1e-16), Lebedev 1900, Millikan 1909, the 2019 kilogram work. A secondary source puts Nichols-Hull within ten percent of Maxwell; the original was not read.

**Would kill it**
- Claim: Evenson 1972 is a measurement of c that could have come out otherwise, because its metre (krypton) and second (caesium) were defined separately. Refuted if either the wavelength or the frequency in that work turns out to have used an assumed value of c. Proposed check date (Claude's, not Josh's): 2027-01-15, by reading the full 1972 paper.

### 2026-12-29, addendum: the time section

**Checked**
- Four claims about time that Claude drafted in the project chat and Josh said yes to checking and merging into the Evenson post. Read through the same page summariser: the abstract of Bailey et al. 1977 (not the paper), Chou et al. 2010, Hafele-Keating 1972 (abstract, plus Wikipedia for the predictions), the hydrogen-maser/caesium comparison (Nature Physics 2018 abstract), Lange et al. 2021 (abstract), a trade article for GPS, Wikipedia for Michelson-Morley, and the 1927 Davisson-Germer paper.
- Recomputed the 33 cm shift, the GPS daily rates and the muon ratio.

**Found**
- Muons: factor 29.33, lifetimes 64.419(58) and 64.368(29) microseconds, agreeing with prediction to 2 parts in 1,000 at 95 percent confidence.
- 33 cm: predicted 3.6e-17, measured (4.1 +/- 1.6)e-17.
- GPS: +45.7 from height, -7.2 from speed, net about 38.5 microseconds a day (computed). The article says 38.
- Clocks flown and brought back: -59 +/- 10 ns east (predicted -40 +/- 23), +273 +/- 7 ns west (predicted +275 +/- 21).
- Davisson-Germer: the 1927 paper's 1.67 angstrom is computed from the voltage. Two teaching pages give 0.165 nm from the 50 degree peak.

**Failed**
- The draft backed "two clocks part, meet and disagree" with muons and the 33 cm clocks. Neither parts and meets. Hafele-Keating does, so it was added.
- "The rule doesn't depend on what the clock is made of" is tested directly for gravity (hydrogen, caesium, ytterbium). No side-by-side trip of two unlike clocks was found in this check. The muon result only shows that a decay follows the same speed factor.
- The 33 cm result is only about 2.6 times its own error.
- Michelson-Morley shows the round-trip speed is the same in every direction. Alone, it does not show c is the same for every observer, which is how it was offered. The post uses the narrower wording.
- 1.65 angstrom was not found in the 1927 paper itself.
- The causal-order point is a consequence of the theory, not a measurement. It is labelled that way in the post.

**Would kill it**
- Claim: elapsed time depends on the path and not on the kind of clock. Refuted if two unlike good clocks carried together over one trip come back disagreeing by more than their errors. Proposed check date (Claude's, not Josh's): 2027-01-15, by searching for a published test of that kind.
