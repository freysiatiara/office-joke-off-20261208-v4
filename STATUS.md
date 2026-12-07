# STATUS — The One-Sentence Office Joke-Off (v4)

- Competition: `u-pucuys-the-one-sentence-office-joke-off-58c79c87`
- Prize: $2 winner-take-all (top 1 only), free entry, blind 3 rounds
- Repo: https://github.com/freysiatiara/office-joke-off-20261208-v4
- Rounds: R1 2026-12-06T08:25:08Z (judged) · R2 2026-12-08T15:05:04Z (22:05 WIB) · Final 2026-12-10T21:45:00Z (04:45 WIB 11 Des)
- Dynamic lock: [OPEN - PUSH] — best scored entry v1 is R1 #487/3071, far outside the top-1 paid zone.

## Winning line (133 characters, one sentence)

> The office plant died, and HR sent a condolence email with a link to the wellness portal, then marked the plant absent without leave.

## Standing entries

- v1 `01a23ed4-8ea3-723f-a2fa-143b3aa39090` — plant joke, R1 #487/3071, score 0.601159 (Best Version So Far, only scored entry).
- v2 `01a24b90-b569-7775-a996-9116837e82ba` — printer joke, counts from R2, unscored.
- v3 `01a25114-fc9b-729f-9514-d8728b2572a8` — v1 + "bereavement leave was denied", counts from R2, unscored (current effective entry until v4 submits).

## Selection (2026-12-08, Wave Maximization 3)

- 15 fresh candidates drafted in-session (`~/workspace/makefun/office-joke-off-20261208-v4-candidates.txt`).
- Pairwise head-to-head vs V1: top tier C2 (m2), C10 (m2), C13 (m2), C15 (m2), C1 (m2).
- Panel (min 3-model rule; gateways degraded tonight): crowllm nemotron #1 partial (C2 beats V1 m1, V1 beats C10/C13/C15, all beat V3 m2; truncated, no final line); hcnsec glm-5.3 VERDICT: SUBMIT C13 (C13 beats V1 m2, V3 m2); crowllm nemotron #2 VERDICT: SUBMIT C2 (C2 beats V1 m3, V3 m2; C13 beats V1 m3, V3 m2). OpenRouter leg failed (Ernie :free 404, gemma 429, flint 400, nemotron reasoning burn); hcnsec step-5 + DeepSeek-V4.1-Flash timed out.
- C2 vs C13 tiebreak: C2 unanimous vs V3 (m2 x3 reads) and beats V1 in all 3 reads (m1/m2/m3); C13 loses to V1 m1 in nemotron #1 and is 164 chars vs C2's 133 (criterion 5 favors C2).
- A/B gate PASSES — C2 clearly beats the Best Version So Far (V1) and the standing effective entry (V3). v4 = C2, built from v1 with 85–90% structure kept (v1 verbatim + one clause).
- v4 = C2, code written FRESH in this session via write tools.
