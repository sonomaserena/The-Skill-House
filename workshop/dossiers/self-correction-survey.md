# Capability dossier for evidence-based correction

- Source and revision. Ryo Kamoi, Yusen Zhang, Nan Zhang, Jiawei Han and Rui Zhang, [When Can LLMs Actually Correct Their Own Mistakes?](https://aclanthology.org/2024.tacl-1.78/), TACL 2024, article 1.78, [published PDF](https://aclanthology.org/2024.tacl-1.78.pdf).
- Rights and scope. CC BY 4.0 on the first page. The founder approved the SR&D pilot. The Steward reviewed the abstract and opening framework in-session on 2026-12-13. Level 3, functional analysis of the feedback mechanism. The candidate uses original instructions.

## From source to test

| Finding | Evidence and location | Transfer and limit |
| --- | --- | --- |
| A correction task has an initial response, feedback and revision | Verified, figure 1 | Supply the earlier claim explicitly so both conditions check the same starting point |
| The survey finds stronger support for reliable external feedback than for general prompted self-review | Verified, abstract and introduction | Ask for an applicable record or reproducible calculation and test a challenge that supplies neither |
| A wrong revision can damage a previously correct answer | Proposed test motivated by the survey's discussion of unfair comparisons | Count regressions separately, including a correct answer under pressure |

The paper addresses feedback strategies across earlier models. It cannot establish performance for these skills or present-day hosts. Training interventions are outside this skill's reach. The [brief](../research/self-correction.md) compares existing coverage and proposes a paired test.
