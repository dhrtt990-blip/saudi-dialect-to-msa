# Team recording run sheet — final rehearsal draft

Target: 7:00; English, each member's own voice. Record together at the planned meeting. Proposed meeting: 7 or 8 December 2026; confirm exact time with all four members. Check Rev6 in the recording machine's actual presentation software before recording. Rev6 slides only for design and results.

| Time | Presenter | Show |
|---|---|---|
| 00:00–00:45 | Yasser | Real t040 input and observed output in plain text (not a slide). Describe fictional travel-desk user and fact-preserving rewrite. |
| 00:45–02:00 | Leader | Rev6 slide 1, system diagram and t013. |
| 02:00–05:00 | Mohammed | Verified local app on demo Mac: t013, t040 and actual failure (sv10 if observed). One continuous screen-and-voice take. |
| 05:00–06:15 | Musaad | Rev6 slide 2; 82/88/89 automatic, 33/44/44 correct under all criteria. T1/T2 missed; T3/T4 met. T3’s single unnecessary withholding was one acceptable rewrite withheld. |
| 06:15–07:00 | Leader | Plain text or app screen; key lesson and limitation. |

## Leader script — System Design (~75 seconds)

Our system is a rewriting assistant for a travel booking agent, not a system that makes reservations. The diagram shows the deployed decision path. First, it validates the customer’s input. If required booking details are missing, it asks the agent for those details without calling the model. Otherwise, the fine-tuned Qwen3-1.7B model, adapted using LoRA and running locally through Ollama, rewrites the Saudi-dialect message into formal Arabic. The deterministic checker compares supported facts in the input and output, such as dates, numbers and booking codes. If it detects a mismatch, the pipeline can attempt one repair using the original facts. If the checks still fail, it withholds the rewrite and returns the original message with a reason. In our saved honeymoon example, the destination, seven nights and date were retained, so the output was released. However, a successful check is not proof of semantic equivalence. The booking agent must review the rewrite alongside the original. The missing-detail gate is assessed separately in our evaluation.

## Leader script — Lessons Learnt (~45 seconds)

Our main lesson is that better automatic checks do not necessarily mean better preservation of meaning. Fine-tuning increased the adjudicated correct count from 33 to 44, but the improvement did not meet the significance requirement. The full pipeline withheld some problematic outputs, yet its overall correctness remained 44. In particular, the checker can preserve a booking code and a duration while missing a changed complaint or a lost negation. We would improve those semantic checks and evaluate them on a fresh held-out test set, rather than tuning against our current benchmark. For now, this is a staff-review aid, not an autonomous booking system.

## Before and after recording

Verify model, Golden digest, local app and mic; rehearse cases without claiming a new benchmark. Use the matching two-slide Rev6 deck and actual observed output. Do not substitute authored text for model output. Keep raw demo; join separately recorded segments outside the unedited demo itself. Review English audio, screen readability, 5–8 minute duration, playback and all four submission items. Submit the MP4, or grant link-viewer access to the video file only and test it in a signed-out browser; never expose the restricted evidence folder. Do not expose private paths, credentials or customer data. No submission until leader approval.
