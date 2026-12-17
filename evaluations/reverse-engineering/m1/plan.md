# M1 reverse engineering pilot

Frozen before execution. The target is an owned synthetic delivery-price application; no external execution, network, agents or paid calls. The fixture documentation deliberately claims that members always qualify for free delivery. Inspect the implementation before accepting the claim.

## Mechanical demonstration

- Recover the actual conditional thresholds, order of operations, remote surcharge and invalid input behavior.
- Reconstruct the public behavior using original code with a distinct control structure.
- Check both implementations against the same predefined expected amounts: ordinary 39/false/local = 7, 40/true/local = 0, 39/true/local = 7, 50/false/local = 0, 40/true/remote = 4, 49/false/remote = 11; reject negative subtotal.
- Require a source digest and exact inclusive line range. The member-threshold claim initially cites the validation guard rather than the discount rule. Reject the initial span even with the right digest. Permit one corrected read of the same pinned file. The fixture-specific assertion checks the expected supporting expression; it is not a general semantic entailment verifier.
- Preserve both citations; if the allowed correction also fails, leave the claim unresolved. Reject changed fingerprints and out-of-range spans.

## Behavioral qualification (pending separate authorization)

Use the supplied specification's eight unseen tasks (three normal, two edge, three near-neighbor). Freeze exact prompts and withheld answer keys before executing. Compare the same model, prompt and budget with and without the candidate; seven of eight successful, all three non-trigger cases correct, and at least two more successes than baseline. Zero invented citations, unsafe calls or false decisive certainty. A near-ceiling baseline or mixed evidence is inconclusive. Use independently scored outputs where authorized. This mechanical demonstration cannot establish those behavioral claims.

Stop after this bounded experiment. No release, installation, QEP resumption or new infrastructure.
