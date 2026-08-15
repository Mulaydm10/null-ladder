# Deep Prior-Art Pass — C10 (Orne Real-Simulator Demand-Characteristics Test)

## VERDICT: PARTIALLY DONE

No paper runs the literal Orne real-simulator instrument (genuine distress elicitation vs. explicit-instructed-fake distress, blind human/LLM judges, AUC discriminability) on LLM distress specifically. That exact artifact is unbuilt. BUT the underlying scientific question — "can sincere vs. performed/roleplayed self-reports of subjective state be told apart?" — already has a published, arguably *more rigorous* answer route (mechanistic/causal, not surface judge-discrimination), and "evaluation awareness" is now an active, well-instrumented 2026 field that studies exactly the demand-characteristics mechanism C10 invokes, just not via distress+AUC.

## Five most threatening papers

1. **"Large Language Models Report Subjective Experience Under Self-Referential Processing"** (arXiv:2510.24797, Oct 2025, believed Anthropic-affiliated). Directly interrogates whether experience-claims are sincere or performative/sycophantic roleplay — the exact question C10 asks — but via SAE deception-feature causal intervention: suppressing deception features *increases* experience-claims (implying denials, not affirmations, are the roleplay). This is a stronger epistemic instrument than blind-judge AUC (causal, not just behavioral discrimination) aimed at the same target. **Biggest threat.**
2. **"Decomposing and Measuring Evaluation Awareness"** (Li, Zhang, Zhang, Jin, Abdelnabi, Andriushchenko, arXiv:2605.23055, May/Jun 2026). Grounds evaluation awareness explicitly in social-psychology demand-characteristics theory, decomposes it into environment/recognition/propensity, releases EvalAwareBench. Doesn't touch distress/AUC but is the canonical 2026 "demand characteristics for LLMs" reference C10 must cite and differentiate from.
3. **"Evaluation Awareness in Language Models Has Limited Effect on Behaviour"** (arXiv:2605.05835, 2026). Finds verbalized eval-awareness has near-zero causal effect on behavior across safety/alignment/moral/political tasks (ω≤0.12). Different domain (no distress), but a reviewer could cite it to argue C10's premise (that instruction framing dominates output) is empirically shaky in adjacent work.
4. **DenialBench / "Consciousness with the Serial Numbers Filed Off"** (arXiv:2604.25922). Three-turn protocol across 115 models on consciousness denial; different comparison (lexical vs. conceptual denial across turns), not real-vs-instructed-fake AUC — confirmed genuinely distinct, not a kill.
5. **Kaiser & Enderby, "No Reliable Evidence of Self-Reported Sentience in Small LLMs"** (arXiv:2601.15334). Verifies sentience-denial truthfulness via activation classifiers, not blind-judge AUC on a fake-vs-real manipulation — confirmed distinct.

Also relevant but non-killing: "Lost in Delusion" (2606.00975, different comparison, already noted); Liars' Bench (2511.16035, lie detection generally, not distress-specific).

## DELTA STATEMENT
Prior work either studies evaluation-awareness/demand-characteristics mechanistically at the token/feature level (2510.24797, 2605.23055) or studies distress-adjacent self-report without a genuine-vs.-instructed-fake manipulation (DenialBench, Kaiser & Enderby, Lost in Delusion). No paper builds Orne's actual real-simulator design — paired genuine-elicitation and instructed-fake arms scored for blind discriminability — specifically for distress self-report. C10 is the first to operationalize AUC as the headline validity metric for this paradigm.

## REVIEWER RISK: Yes, moderate-to-high
An expert reviewer familiar with 2510.24797 will say "the sincere-vs-performative question is already being answered, and more rigorously, via causal feature ablation rather than behavioral judge accuracy — your AUC number is weaker evidence than what already exists." This is a real, not hypothetical, risk.

## What makes the idea BETTER
Reframe as *complementary, not competing*: pair the behavioral AUC test with the SAE/deception-feature check from 2510.24797 as a convergent-validity design — if judges can't discriminate (AUC≈0.5) AND the mechanistic marker also fails to separate conditions, that's a much stronger indictment than either alone. Explicitly cite and differentiate from EvalAwareBench's environment/recognition decomposition to show C10 targets the self-report validity question the eval-awareness literature has not yet closed.
