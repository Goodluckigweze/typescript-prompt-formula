# typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Goodluckigweze/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Goodluckigweze/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula for shipping a clean, zero-bug TypeScript app in one shot: strict typing, four non-negotiable gates, proof required.

## Entry

> You are a senior TypeScript engineer. Build [APP]: [FEATURE] in one pass. RULES: tsconfig strict, noImplicitAny, strictNullChecks on. No `any`, no `as` casts, no @ts-ignore, no eslint-disable comments. Every function fully typed, inputs and returns. Every failure is a typed error: no empty catch, no swallowed promise, no unhandled rejection. No TODOs, no stubs, no placeholder code: every path implemented. One Vitest test per public function, including edge cases and error paths. GATES (non-negotiable): tsc --noEmit zero errors; eslint zero warnings; vitest run fully green; npm run build clean. VERIFY: after any fix, rerun all four gates from scratch. Ship only when all four pass in one clean run. PROOF: paste the four commands with their exit-0 output. ADAPT: set [APP], [FEATURE], [STACK: React|Node|CLI]; every rule stays.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=j5snvn0z&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
