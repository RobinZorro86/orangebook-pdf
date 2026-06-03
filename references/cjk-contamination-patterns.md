# CJK Language Contamination Patterns

> Encountered during BASE.jp Orangebook V2.0 generation (2026-05-31).
> Subagent (delegate_task) writing mixed Chinese/Japanese content occasionally inserted Korean, Russian, and Arabic characters.

## Detection Command

```bash
grep -Pn '[\x{AC00}-\x{D7AF}\x{1100}-\x{11FF}\x{3130}-\x{318F}\x{0600}-\x{06FF}]' INPUT.md
```

Returns 0 lines if clean. Any hit = contamination that must be fixed before PDF rendering.

## Known Contamination Replacements

| Contaminated | Correct | Context |
|---|---|---|
| `가능한` (Korean) | `可能な` (Japanese) | "海外販売 가능한 自動判定" → "海外販売可能か自動判定" |
| `연속` (Korean) | `連続` (Japanese) | "8年 연속 No.1" → "8年連続 No.1" |
| `대부분` (Korean) | `大部分` (Chinese) | "대부분 무료" → "大部分無料" |
| `이상의` (Korean) | `以上になったら` (Japanese) | "月商300万円 이상의になったら" → "月商300万円以上になったら" |
| `액` (Korean) | `額` (Japanese) | "移行コストvs節約액計算" → "移行コストvs節約額の計算" |
| `관심사` (Korean) | `関心` (Japanese) | "관심사・价值观" → "関心・価値観" |
| `느낌` (Korean) | `体験` (Japanese) | "段ボール开封時の 느낌" → "段ボール開封時の体験" |
| `가` (Korean particle) | `す` or context-appropriate | "検索上位화가ければ" → "検索上位化すれば", "SNS마다" → "SNSそれぞれ" |
| `마다` (Korean particle) | `それぞれ` or remove | "SNS마다段階的な" → "SNSそれぞれ段階的な" |
| `البحث` (Arabic) | `検索` (Japanese) | "Twitter/X البحث原文" → "Twitter/X 検索原文" |
| `كرار` (Arabic) | `リピート` (Japanese) | "كرار购买" → "リピート購買" |
| `конкретизации` (Russian) | remove or replace | Remove or replace with appropriate Japanese/Chinese term |

## Root Cause

When mixing Chinese and Japanese text in delegate_task prompts, the LLM sometimes "bleeds" characters from phonetically or semantically similar CJK languages. This is especially common with:
- Korean particles (가, 마다, 이) replacing Japanese particles (가 → が → の/す/を)
- Korean vocabulary (연속, 대부분, 가능한) replacing identical-meaning Japanese words
- Arabic words appearing when the model "slips" into another language context

## Prevention Strategies

1. **Explicit language instruction**: In delegate_task prompts, specify "Write entirely in Chinese with Japanese terms in their correct Japanese forms. Do NOT use Korean, Russian, or Arabic characters."
2. **Post-generation scan**: Always run the grep command above before rendering PDF.
3. **Batch Python fix**: When many contaminations are found, use a Python dict replacement script (as done for BASE V2 — 18 replacements in one pass).