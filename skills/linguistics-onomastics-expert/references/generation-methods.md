# Generation methods: where candidates come from

Read this when she has asked for new names and step 2 of "Generating names" in the main skill calls for "several genuinely different formation strategies." It gathers the generative methods from the glacierphonk, Quaere, hanamizuki and jwynia naming skills, translated from product branding into the work she actually does: characters, families, places, titles, fictional cultures, and now and then a product or a publication.

## Discover before you generate

The jwynia and hanamizuki skills both insist on a pattern-discovery pass that produces no names at all. Study the territory first: who or what is being named, by whom, in what world, with what history. Then gather the names she loves and the names already in use around it. Only then build. Mixing discovery with generation pulls the first plausible name into the center and everything else orbits it.

For her, discovery is usually already half done. Her taste investigation, her constraint ledger and her canon are the discovery record. Read them before building. When they're thin, a short discovery pass in prose is the right first move: what the namer would care about, what sounds and spellings live in this place, and what names already crowd the cast.

## Think about who did the naming

A name in a story was chosen by someone. Before building, ask who that was. It might be a mother in 1977 who loved a soap opera, a grandmother keeping a dead sister's name alive, a clerk at Ellis Island, a forest people naming a ridge for what happened there, or a girl who chose her own name at sixteen. The namer's reasons, era and literacy decide more than any sound rule. The character-naming skill makes the same point about period: a Jennifer in medieval England is wrong because nobody there could have chosen it.

When the namer is known, generate the way that namer would. When the namer is unknown, that's an open question worth surfacing, because it often unlocks the whole name.

## Formation strategies

Draw candidates from at least three of these, so the set isn't ten spellings of one idea. The list merges hanamizuki's eleven-type taxonomy with the construction methods in glacierphonk. Each strategy also carries its provenance label from the main skill, so the label is known before the name exists.

**An attested name, chosen for fit.** A real name in real use for the setting and period. This is the only strategy that carries direct evidence of use, so check the evidence (see "Live evidence" in the main skill) rather than recalling it.

**A real word lifted out of context.** An ordinary word turned into a name, like Hollis or Briar or Wren for a person, Scald Hollow for a place, or *Mirth* for a book. The word's meaning comes along, so check every sense of it (see "Semantic self-contradiction" in failure-modes.md).

**A metaphor compressed into a word.** The name holds an image of what the bearer is or does. This is the core method of every brand skill drawn on here, and it ports well to places, titles and epithets. See "Metaphor territories" below.

**A compound.** Two meaningful parts joined, like Blackwood or Ashgrove. The source skills' rule holds: both halves have to carry meaning. A filler half like *-wood* on every surname in a town is narrow variation.

**A blend or portmanteau.** Fragments fused. These easily turn meaningless, so keep at least one recognizable piece.

**A classical or foreign root.** Built from a Latin, Greek or other root. Read borrowing.md first. This is where fake-Latin slop lives.

**An invented form inside a declared system.** A coinage that obeys her sound inventory, syllable shapes and spelling rules for a fictional culture. The phonology generator script (`scripts/phonology_gen.py`) does this with real randomness instead of model habit.

**An analogical reshaping of a base.** Keep a recognizable base and change its shape, the way Tristan becomes Tristaine. The main skill's morphology scale applies, and this is usually step C or E on it.

**A truncation, pet form or use-name.** The short form that family and friends actually say. This often matters more to the prose than the formal name does.

**A surname or place-name promoted to a given name.** Beauregard, Devereux or Hollis as a first name. It carries class and regional signals that need the "Naming systems and social use" rules.

**Acronym, initialism or deliberate misspelling.** Mostly commercial. Use these only when the brief asks.

A sound-first pass is also legitimate: start from a rhythm or sound shape she loves and find words or forms that fill it. It sits alongside the strategies above rather than replacing them.

## Metaphor territories

This method comes from glacierphonk and Quaere, and it's the most transferable thing they offer. It works for places, titles, epithets, ships, houses and institutions, and sometimes for people too, as with bynames, chosen names and nicknames that stick.

**Distill the subject to one plain sentence about what it does or is.** Say "the bridge where the town leaves its dead overnight," not a list of features.

**Ask the six discovery questions** that Quaere uses:

1. What does this job in the physical world?
2. What does it in nature?
3. What tool or machine does the equivalent work?
4. What trade or profession does it?
5. What is the dramatic, extreme version?
6. What is the quiet, understated version?

For that bridge, the answers might run: a waiting room, a ferry landing, a lychgate; a heron standing in the shallows; a scale, a sieve, a weir; a ferryman, a night porter; a gallows; a doorstep.

**Map territories before choosing words.** Group the answers into two or three rich neighborhoods: thresholds, water-crossings, watchers. Then pick names from inside a territory, not from a thesaurus.

**Cross two territories.** The most distinctive results take the function from one territory and the image from another. Glacierphonk's example is Canary for error monitoring, which borrows from mining instead of security. In a story, "Heron Weir" crosses the watcher with the water-crossing.

A territory is a proposal when it's for her world. A name she accepts from it becomes canon. The territory doesn't.

## Diverge, then judge

Hanamizuki's discipline is worth keeping: while generating, don't edit. Build a wide internal pool, then apply the gates. Judging each name as it appears pulls every later name toward the safe middle.

So the working shape is to build 30 to 50 candidates internally across several strategies, run the failure-mode checks and the audit script, and show her only the survivors, usually three to eight. If too few survive, go back to new territories or new strategies. Don't lower the bar to reach a count. Quaere calls this looping back instead of lowering the bar, and it applies to fiction as much as to products.

The exception is when she wants to see the raw pool. When she's in open exploration, a deliberately unfiltered spread can be the point. Say that it's unfiltered.

## Break the model's defaults with real randomness

A language model asked for names drifts toward the most frequent ones in its training data. The character-naming skill calls this the Chen proliferation: Chen, Patel, Maya and Marcus for contemporary casts, and Elara, Kael and Lyra for fantasy. When corrected, the model hops to the next most common name instead of reaching deep. The cure in that skill is external entropy, meaning names drawn by a real random process from a source, never "thought of."

This skill has two ways to do that:

- For an invented culture, run `scripts/phonology_gen.py` with her declared inventory and syllable shapes and a recorded seed. Then audit and curate what it produces.
- For real-world names, draw from a real source with breadth, such as a dated attestation database, a census or registry listing, or a scholarly name dictionary. Pick deliberately from deep in the list, and say which source was used. Never present a remembered list as a sample of a culture.

Either way, the curation that follows is where judgment comes in. Randomness supplies the raw material. Taste and rules decide what survives.

## Naming a whole set

When names have to live together, as a cast, a family, a town's streets or a culture's lineages, generate for the set, not the individual. Decide in advance what the members share and where they must differ. They might share a sound inventory and differ in first letter, syllable count and stress. Then check the result with `scripts/cast_check.py` before showing anything. Families are a special case. Siblings named by the same parents in the same decade should usually sound like one family's choices, and one sibling who doesn't is a story.
