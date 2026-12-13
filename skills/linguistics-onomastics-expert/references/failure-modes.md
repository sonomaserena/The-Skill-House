# Failure modes: why a name isn't working, and generic-AI names

Read this in two situations: when she says a name "isn't right" and wants to know why, and before showing any generated candidates. It merges jwynia's naming diagnostic states, the character-naming states, and the anti-pattern lists from glacierphonk and Quaere.

## Diagnosing a name she already has

When she brings a name that bothers her, find which kind of trouble it is before fixing anything. These five states come from jwynia's naming skill, with the character-naming states folded in.

**It doesn't feel right, and she can't say why.** This is the most common one. Work through the main skill's layers one at a time and look for a conflict between them. The sound may fit while the spelling fights it, which is the Caelolaemon situation. The meaning may fit while a second sense of the word undercuts it. The name may fit the character while the era is wrong. Offer candidates for the cause and test them against her other names. Never tell her what she feels.

**The names don't belong together.** A cast, family or culture reads as if it were drawn from three different books. Jwynia's example is Kael, Brightwood and Zephyrine in one kingdom. Check whether there's a shared sound inventory, shared syllable shapes, a shared naming convention and a namer who would plausibly produce them all. The fix is usually to declare the system (a proposal until she accepts it) and regenerate the outliers, or to make the outlier meaningful: she's the one whose mother was from away.

**It's forgettable, or it blurs.** Readers lose track of who's who. Look at collisions across the cast: shared first letters, shared openings, matching endings and syllable counts, and near-spellings like Sarah and Sara, Mike and Mark, or Lee and Leigh. Run `scripts/cast_check.py`. The character-naming skill's fix is to vary first sounds, syllable count and stress across the people who share scenes.

**It sends the wrong signal.** The name implies the wrong era, class, region, age or genre. A Jayden in Victorian London, or a grandmother named Madison in a story set in 2020, would be hard to believe. For real-world names, check the name against dated evidence for the period and place. Don't rely on a feeling about whether it sounds old.

**It doesn't work in practice.** Readers can't say it, can't spell it after hearing it, or can't find it again. For fiction this is a softer problem than for a product, but an audiobook narrator, a reader recommending the book aloud and a search bar all have to handle it.

## Generic-AI names

These are the patterns that make a name look machine-made. The brand skills call it AI name slop. The fiction version is just as recognizable. Check every generated pool against this list and cut or rework anything it describes.

**Median names.** The model drifts to the most frequent names in each category it imagines. Contemporary casts fill up with Chen, Patel, Garcia, Kim, Maya, Marcus, Sofia and Aiden. Fantasy casts fill up with Elara, Kael, Lyra, Seraphina, Thorne, Aric, Kaelen, Vex and Nyx. The giveaway is that a correction hops to the next most common name instead of reaching deep. The fix is the randomness methods in generation-methods.md, not willpower.

**Suffix addiction.** The same few endings everywhere. In brands that's -ly, -ify, -ora, -ix and -able. In fantasy it's -ael, -ion, -wyn, -ara, -iel and -eth. Ten candidates sharing one ending is narrow variation unless she asked for that family.

**Meaningless portmanteaus and fake classical mashups.** Syncora, Nexagen, Cognivex, Luminex. In fiction it's a "Latinate" place name assembled from nothing. It sounds impressive for two seconds and then reads as empty.

**Thesaurus picks.** Apex, Summit, Zenith, Catalyst. In fiction it's the town called Shadowmere or the villain called Malice. The word was found by looking up synonyms for the quality, not by finding something that works like it.

**Filler compounds.** Smart-, Cloud-, Auto- and -Hub, -Stack, -Flow in brands. Shadow-, Storm-, Blood- and -fall, -heart, -bane in fantasy. Cover each half in turn. If either half could be swapped for a synonym with no loss, the compound isn't carrying meaning.

**The apostrophe catastrophe.** K'tar'nak'vul. An apostrophe needs a declared job, such as a glottal stop or an elided vowel, and should be used sparingly. The same goes for decorative ⟨y⟩, ⟨ae⟩ and doubled letters that don't do anything.

**Unpronounceable on purpose.** Clusters piled up for an alien feel, like Xzylthrix. A hard name can be right, but its difficulty should come from a declared sound system, not a keyboard.

**The kitchen sink.** A name trying to carry every theme at once.

**The inside joke.** A meaning that only the author can see. That can be fine, since private resonance is allowed, but it shouldn't be counted as something readers will receive.

## Tests worth running on any candidate

These come from the brand skills and adapt cleanly to fiction:

**The swap test.** Could this name be moved to a different character in a different book and work just as well? If so, it isn't specific to its bearer. This is glacierphonk's sharpest slop detector.

**The "what else does it mean?" check.** Look at every common sense of the word or its parts, including idioms and slang, not just the sense being used. A name whose second meaning fights the character will be read that way by somebody. This is glacierphonk's "semantic self-contradiction."

**The hearing-to-spelling test.** Say it once and see whether it could be written down. Read it once and see whether it could be said. Fiction can choose to fail this one, but it should be a choice.

**The origin test.** Can the name's reason for existing be stated in a sentence: who named this person, or why the place is called that? Quaere's rule is that no name reaches the user without its origin story. For her, that's the namer's story or the formation record the main skill already requires.

**The occupied-territory check.** Is the name already strongly attached to a famous character, a franchise or a well-known person? Search, and don't trust memory.

## How these fit the main skill's rules

None of these patterns makes a name objectively bad. The main skill's rules still hold: an unfamiliar form is never defective, and her taste outranks any list. A median name can be exactly right when the character is meant to be ordinary, and that's a choice to name, not a failure. Apply the checks to generated candidates by default. Apply them to her own names only when she asks for a diagnosis.
