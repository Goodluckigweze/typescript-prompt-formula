"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Stdlib only. Run: python3 main.py
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURE] in one pass. "
    "RULES: tsconfig strict, noImplicitAny, strictNullChecks on. "
    "No `any`, no `as` casts, no @ts-ignore, no eslint-disable comments. "
    "Every function fully typed, inputs and returns. "
    "Every failure is a typed error: no empty catch, no swallowed promise, "
    "no unhandled rejection. "
    "No TODOs, no stubs, no placeholder code: every path implemented. "
    "One Vitest test per public function, including edge cases and error paths. "
    "GATES (non-negotiable): tsc --noEmit zero errors; eslint zero warnings; "
    "vitest run fully green; npm run build clean. "
    "VERIFY: after any fix, rerun all four gates from scratch. "
    "Ship only when all four pass in one clean run. "
    "PROOF: paste the four commands with their exit-0 output. "
    "ADAPT: set [APP], [FEATURE], [STACK: React|Node|CLI]; every rule stays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY), "bytes:", len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
