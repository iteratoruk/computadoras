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
| 4 | 6 to 12 December 1971 | The suitcase of order 1 was drawn on Christopher's number: whole. Peter's node was finished on the Thursday. |
| 5 | 13 to 19 December 1971 | The part was drawn on Christopher's number: no part died. Peter's echo, his first program and mend B ran. He waited from the Wednesday. |
| 6 | 20 to 26 December 1971 | The part and the street were drawn on Christopher's number: no part died, and the street stayed open. The week is marked. The bench is closed on Friday 24 December on Christopher's word, with no draw. Peter's fourth writing ran. Emilia sat at it. The mend was burned on the Thursday and ran. Emilia sat at the mended machine: yes on one condition on the machine. The bench stopped for Flores, and his word was not given. Closed on Christopher's word of 27 December 2026. |
| 7 | 27 December 1971 to 2 January 1972 | The part and the street were drawn on Christopher's number: no part died, and the street stayed open. The week is marked. No milestone feast. The number was given before the request was written: the request says so. |
| 8 | 3 to 9 January 1972 | The milestone feast closed the whole week, on its die for more. No part died and the street was open. |
| 9 | 10 to 16 January 1972 | No part died and the street was open. |
| 10 | 17 to 23 January 1972 | The suitcase of order 2 was whole. No part died. The street closed the bench from Thursday 20 January, and its die for more gave six. |
| 11 | 24 to 30 January 1972 | Opened on Thursday 27 January. No part died and the street was open. |
| 12 | 31 January to 6 February 1972 | No part died in either node and the street was open. |
| 13 | 7 to 13 February 1972 | Drawn on the number Christopher gave on 28 December 2026, when the week opened and not before: no part died in either node and the street is open. The four lines to CORFO have a request of their own, 0014. |

## How a draw is made

Settled by Christopher on 20 December 2026. No draw is made on the room's own number.

1. The room writes a request under `outside/draws/`. It names each die, the odds, and how a roll maps to each face. The room commits and pushes it on its own. One request a week names every draw of that week, and one number answers it. From week 8 the request for the next week is pushed with the report that closes a week.
2. The room records the asking: in a second commit of its own it lists the request below, under "Requests waiting for a number", and pushes that. Only then is Christopher asked.
3. Christopher gives his number: six throws of a die, in order. A number that arrives when no request is pushed and waiting is not used. The room pushes the request, records the asking, and asks for a fresh one. Ruled by Christopher on 27 December 2026, after week 7's number came before its request.
4. The room runs `outside/draw <the request> <the number>`. A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides). The tool writes the faces below, and names the commit that recorded the asking.
5. The room commits and pushes this log on its own. Only then is Peter told what he sees.

The tool refuses a request that is not pushed, a request with no later pushed commit that adds it to the list of those waiting, and a second draw on the same request. A request is known by its file. It may be withdrawn before its number is given, by a commit that removes the file and says why, and never after.

The tool cannot know when Christopher gave his number. It proves that the request was pushed and the asking recorded before the draw was run. That the number came after the asking is the room's word and Christopher's.

## Requests waiting for a number

| Request | Applies | Note |
|---|---|---|
| `outside/draws/0017-week-15.toml` | The start of week 15, Monday 21 February 1972 | The first week of phase 1, at phase 1's odds: the part in two nodes, the gate's feast, the street in a week that is not marked, the Telégrafo's relay, and the four lines each day. It replaces request 0013, withdrawn on 29 December 2026. Asked of Christopher on 29 December 2026. The mills' paper for the week is not written until its lines are drawn. |

## Draws due later, with no request yet

| Draw | When it applies | Note |
|---|---|---|
| The line | Each plant, each day | Not before the pilot. The bench node is not a plant. Ruled by Christopher on 21 December 2026. |
| The part | Each node, each week | Two nodes are built, from week 12. Each week's request names the packages seated when the week opens. |
| The street | Each week, from week 6 | The marking of the weeks is in `outside/calendar.md`. |
| A milestone feast | The week after Flores says the first program is accepted, and after the gate is accepted | It follows his word, not the trial. The first was taken in week 8. The gate's is taken at the start of week 15, and its die for more is in request 0017. |
| The purse | The gate out of phase 1 | Drawn at the gate out of phase 0 on request 0016: cut by a tenth. At the next gate it is cut one time in three, by a fifth. No request yet. |

## Draws made

The tool writes each draw below this line. A request named here has been drawn and is never drawn again.

### The suitcase, order 1

- Request: `outside/draws/0001-the-suitcase-order-1.toml`
- Commit of the request: `0fc41baba9250da2c73dadb4e2f3b3fd08a5dceb`
- Christopher's number: 655244
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- suitcase: 5 of 6, whole
- unit: not rolled. It is rolled only if suitcase is short.

### Week 5: the part

- Request: `outside/draws/0002-week-5.toml`
- Commit of the request: `a743df585eb601b766e2a4c561e68d784be3c121`
- Christopher's number: 141164
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 77 of 100, lives
- which: not rolled. It is rolled only if part is dies.

### Week 6: the part and the street

- Request: `outside/draws/0003-week-6.toml`
- Commit of the request: `15347f0c323293027ff5d8ca92827d757e9688b6`
- Christopher's number: 546654
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 75 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- street: 2 of 4, open
- more: not rolled. It is rolled only if street is closed.

### Week 7: the part and the street

- Request: `outside/draws/0004-week-7.toml`
- Commit of the request: `fb987c0534d998cdfa733c78569d710ee708baac`
- Christopher's number: 564232
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 73 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- street: 3 of 4, open
- more: not rolled. It is rolled only if street is closed.

### Week 8: the part, the milestone feast and the street

- Request: `outside/draws/0005-week-8.toml`
- Commit of the request: `f764eef288f310162e224347d7176df53839f134`
- Commit that recorded the asking: `abc0204b135dfdc7d5009f1bc61b37e05b5128b9`
- Christopher's number: 531666
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 15 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- feast: 6 of 6, the whole week
- street: 4 of 4, open
- more: not rolled. It is rolled only if street is closed.

### Week 9: the part and the street

- Request: `outside/draws/0006-week-9.toml`
- Commit of the request: `52d6e19002caea36c5b0095155f8e2bcdb9721c1`
- Commit that recorded the asking: `e79e103fc13f477134f83742b3671eda8e24cd32`
- Christopher's number: 324333
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 98 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- street: 10 of 20, open
- more: not rolled. It is rolled only if street is closed.

### Week 10: the suitcase of order 2, the part and the street

- Request: `outside/draws/0007-week-10.toml`
- Commit of the request: `504f4c14c60718afdc1a397bc626a1c628f54f50`
- Commit that recorded the asking: `80a442d49fd8f1e9b7197bdb5c38e44df18254a2`
- Christopher's number: 623265
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- suitcase: 3 of 6, whole
- unit: not rolled. It is rolled only if suitcase is short.
- part: 31 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- street: 1 of 4, closed
- more: 6 of 6, the whole week

### Week 11: the part and the street

- Request: `outside/draws/0008-week-11.toml`
- Commit of the request: `c7381e5b59b448ec45bd4449d9baf175de8ecd61`
- Commit that recorded the asking: `24dc1226ec5c96bc15469fd45c3c62e2de0d02a3`
- Christopher's number: 222324
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part: 19 of 100, lives
- which: not rolled. It is rolled only if part is dies.
- street: 5 of 20, open
- more: not rolled. It is rolled only if street is closed.

### Week 12: the part in two nodes, and the street

- Request: `outside/draws/0009-week-12.toml`
- Commit of the request: `5ec8476c3bd0363d1002302e0ee06dc5cbca591b`
- Commit that recorded the asking: `1100eee82c6adf09a437dfca8ba37e672bceb20b`
- Christopher's number: 453432
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part-first: 36 of 100, lives
- which-first: not rolled. It is rolled only if part-first is dies.
- part-second: 40 of 100, lives
- which-second: not rolled. It is rolled only if part-second is dies.
- street: 14 of 20, open
- more: not rolled. It is rolled only if street is closed.

### Week 13: the part in two nodes, and the street

- Request: `outside/draws/0010-week-13.toml`
- Commit of the request: `5ec8476c3bd0363d1002302e0ee06dc5cbca591b`
- Commit that recorded the asking: `1100eee82c6adf09a437dfca8ba37e672bceb20b`
- Christopher's number: 141155
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part-first: 99 of 100, lives
- which-first: not rolled. It is rolled only if part-first is dies.
- part-second: 62 of 100, lives
- which-second: not rolled. It is rolled only if part-second is dies.
- street: 3 of 20, open
- more: not rolled. It is rolled only if street is closed.

### Week 13: the four lines to CORFO, each day

- Request: `outside/draws/0014-week-13-lines.toml`
- Commit of the request: `da3c5202ad0a877b09ce74ec37faf28ed0daad2a`
- Commit that recorded the asking: `02ee8e5aa59a80eff10f9f5e654542dd3cd2fea1`
- Christopher's number: 345652
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- line-101-1972-02-07: 13 of 20, up
- line-101-1972-02-08: 18 of 20, up
- line-101-1972-02-09: 13 of 20, up
- line-101-1972-02-10: 9 of 20, up
- line-101-1972-02-11: 4 of 20, up
- line-101-1972-02-12: 5 of 20, up
- line-102-1972-02-07: 16 of 20, up
- line-102-1972-02-08: 4 of 20, up
- line-102-1972-02-09: 15 of 20, up
- line-102-1972-02-10: 12 of 20, up
- line-102-1972-02-11: 15 of 20, up
- line-102-1972-02-12: 2 of 20, up
- line-103-1972-02-07: 15 of 20, up
- line-103-1972-02-08: 4 of 20, up
- line-103-1972-02-09: 1 of 20, down
- line-103-1972-02-10: 9 of 20, up
- line-103-1972-02-11: 18 of 20, up
- line-103-1972-02-12: 20 of 20, up
- line-104-1972-02-07: 12 of 20, up
- line-104-1972-02-08: 10 of 20, up
- line-104-1972-02-09: 8 of 20, up
- line-104-1972-02-10: 5 of 20, up
- line-104-1972-02-11: 14 of 20, up
- line-104-1972-02-12: 8 of 20, up

### Week 14: the part in two nodes, and the street

- Request: `outside/draws/0011-week-14.toml`
- Commit of the request: `5ec8476c3bd0363d1002302e0ee06dc5cbca591b`
- Commit that recorded the asking: `1100eee82c6adf09a437dfca8ba37e672bceb20b`
- Christopher's number: 322645
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- part-first: 13 of 100, lives
- which-first: not rolled. It is rolled only if part-first is dies.
- part-second: 13 of 100, lives
- which-second: not rolled. It is rolled only if part-second is dies.
- street: 7 of 20, open
- more: not rolled. It is rolled only if street is closed.

### Week 14: the four lines to CORFO, each day

- Request: `outside/draws/0015-week-14-lines.toml`
- Commit of the request: `da3c5202ad0a877b09ce74ec37faf28ed0daad2a`
- Commit that recorded the asking: `02ee8e5aa59a80eff10f9f5e654542dd3cd2fea1`
- Christopher's number: 365613
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- line-101-1972-02-14: 18 of 20, up
- line-101-1972-02-15: 6 of 20, up
- line-101-1972-02-16: 19 of 20, up
- line-101-1972-02-17: 6 of 20, up
- line-101-1972-02-18: 9 of 20, up
- line-101-1972-02-19: 11 of 20, up
- line-102-1972-02-14: 7 of 20, up
- line-102-1972-02-15: 8 of 20, up
- line-102-1972-02-16: 16 of 20, up
- line-102-1972-02-17: 10 of 20, up
- line-102-1972-02-18: 3 of 20, up
- line-102-1972-02-19: 11 of 20, up
- line-103-1972-02-14: 15 of 20, up
- line-103-1972-02-15: 2 of 20, up
- line-103-1972-02-16: 19 of 20, up
- line-103-1972-02-17: 4 of 20, up
- line-103-1972-02-18: 9 of 20, up
- line-103-1972-02-19: 5 of 20, up
- line-104-1972-02-14: 5 of 20, up
- line-104-1972-02-15: 18 of 20, up
- line-104-1972-02-16: 7 of 20, up
- line-104-1972-02-17: 6 of 20, up
- line-104-1972-02-18: 1 of 20, down
- line-104-1972-02-19: 9 of 20, up

### The gate out of phase 0: the purse

- Request: `outside/draws/0016-the-gate-the-purse.toml`
- Commit of the request: `2dc4bd3e2401091225e4034c90f3fd3ac710ebce`
- Commit that recorded the asking: `e42073c1b52e5c6ba1b0da3dc57bf2dc7f6710e2`
- Christopher's number: 131343
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- purse: 1 of 6, cut by a tenth
