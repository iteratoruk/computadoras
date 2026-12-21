# The room's draw log

Outside the seal. This is the room's book. Peter never reads it, and his ledger names no draw.

The rules are in FOUNDING.md section 8. A draw is made once, at the moment it applies, and never re-rolled. Each draw is entered here, committed and pushed on its own, before Peter is told the outcome. Only then does the outcome go into his ledger, as something he saw.

The odds in force are those of phase 0.

## Calendar

| Week | Dates | What the room did |
|---|---|---|
| 1 | 15 to 21 November 1971 | The campaign began. Order 1 was approved and closed. No draw applied. |
| 2 | 22 to 28 November 1971 | No draw applied. |
| 3 | 29 November to 5 December 1971 | No draw applied. |

## How a draw is made

Settled by Christopher on 20 December 2026. No draw is made on the room's own number.

1. The room writes a request under `outside/draws/`. It names each die, the odds, and how a roll maps to each face. The room commits and pushes it on its own. One request a week names every draw of that week, and one number answers it.
2. Christopher gives his number: six throws of a die, in order.
3. The room runs `outside/draw <the request> <the number>`. A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides). The tool writes the faces below.
4. The room commits and pushes this log on its own. Only then is Peter told what he sees.

The tool refuses a request that is not pushed, and a second draw on the same request. A request is known by its file. It may be withdrawn before its number is given, by a commit that removes the file and says why, and never after.

## Requests waiting for a number

| Request | Applies | Note |
|---|---|---|
| `outside/draws/0001-the-suitcase-order-1.toml` | The start of week 4, Monday 6 December 1971 | 139 pieces and four lots, as `inside/order-1.txt` stood at the end of week 1. It is week 4's one request: no node is built and no plant is on a line when the week opens. |

## Draws due later, with no request yet

| Draw | When it applies | Note |
|---|---|---|
| The line | Each plant, each day | No plant is on a line in phase 0 yet. |
| The part | Each node, each week | No node is built. |
| The purse | The gate out of phase 0, the end of week 19 | |

## Draws made

The tool writes each draw below this line. A request named here has been drawn and is never drawn again.

### The suitcase, order 1

- Request: `outside/draws/0001-the-suitcase-order-1.toml`
- Commit of the request: `0fc41baba9250da2c73dadb4e2f3b3fd08a5dceb`
- Christopher's number: 655244
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- suitcase: 5 of 6, whole
- unit: not rolled. It is rolled only if suitcase is short.
