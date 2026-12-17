# Test results and pre-submit audit (e2)

Gate from RULES.txt: `/output/entry.png` a whole PNG or JPEG, at most
1 MiB (1,048,576 bytes) and 1024 by 1024 pixels.

Runs (grader flags, `python3 -P -s main.py <dir>`):

- Output: `entry.png`, PNG, RGB, 1024x1024.
- Size: 322,622 bytes — under the 1,048,576-byte cap.
- Determinism: two runs produced identical sha256
  `3e8ee1ca0c4339b5c414037d9cf4a55caf6dee0276b5a6e04e77c3147341f9de`.
- Runtime: about 1.4 s per run locally, well under the 60 s run budget.
- Visual check: rendered and inspected three times during the build.
  Round 1: the pointing paw ended behind the cat's head and read as a
  pat, the burst cushion was hidden behind the dog, the speech bubble
  collided with the wall picture, and the front fluff drifts were three
  blank stepping-stone clouds. Round 2: paw shortened to a clear point
  with a gap before the cat, cat shifted right, fluff heaped on the seat
  around the dog's hips, picture moved to the top left, drifts shrunk.
  Round 3: removed the fluff puff stacked on the cat's head puff and
  scattered the floor drifts. Final image reads at a glance: accusing
  finger from the left, retriever proud in the exploded cushion,
  half-lidded calm, paw pointing at the deadpan cat in the fluff,
  one-word defense fully inside the bubble.

## Audit

- Bounty: u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f,
  deadline 2026-12-18T00:01:00Z, paid places 10, free entry.
- Board: blind judged. There is no board cutoff, rank or score to
  measure against before results publish, so no gap, rank prediction or
  winning-candidate claim is made from local numbers. Status: unproven
  until the platform publishes a result.
- Difference from entry 1: entry 1 was an oath paw, fluff wig and a
  spoken excuse. Entry 2 changes pose (sideways pointing paw), cast
  (owner's hand, grey cat) and caption shape (one word, "Him.").
- Rubric fit, qualitatively: retriever proud in exploded fluff with
  calm denial; the accusation triangle lands at a glance; smug
  half-lidded face plus the cat's deadpan stare carry the charm; torn
  flaps, springs, seat fluff and floor drifts tell what happened;
  bold shapes and a limited teal/gold/coral palette.
- Format check is last and is not a quality claim: valid PNG, size and
  dimensions above.
