# What Peter measures and is told at the Santiago exchange: a draft for Christopher

**Settled by Christopher on 28 December 2026.** Every line found for the maker stands. M5: 120 volts across the open pair. M6: one wire is at earth. Line 1: the unit has a local key, so lines 4 and 5 follow as C, and on line 8 the unit holds the line and CORFO sees nothing. Line 6a: the time as 09.11. Line 6b: the number first and then the name in letters. Line 7: not at this exchange today, and he will ask Sweden. Line 10: yes, the Telégrafo gives a relay of its own on rent and its man fits it. Its drive was to be taken from a period relay's sheet if one was found. None was: the lookup of the catalogue of 1971 brought a price and a contact rating for one polar relay, and no figure for its coil. So he says it is on the relay's label, and Peter reads it when it comes. Line 11: not this month. He wants a drawing first and a second visit, no sooner than week 14. Peter went on Monday 31 January 1972 and wrote `inside/exchange-visit.txt` from what his meter showed and what he heard. The draft below stands as it was put.

Outside the seal. This is the room's draft, made on Christopher's word of 28 December 2026. Nothing in it reaches Peter. Christopher settles it line by line before week 12 opens, and only what he settles goes under `inside/`. No draw decides what the engineer says.

Peter goes in week 12, 31 January to 4 February 1972, with his meter, on the engineer's own invitation in the Telégrafo's letter. He has asked eight things on `inside/line.txt`. Christopher added three: what the party who did not clear sees, whether a relay is given, and whether the box is passed. Flores added one on Friday: whether a plant's line can be closed to every caller but one. That is Peter's seventh already.

Each line carries one mark.

- **Found for the maker.** Ericsson Review says it of L M Ericsson's telex exchange, and the room read it on the page image. For Chile it is inferred: the paper of 1965 has Chile buying that maker's exchanges, and no page says how the Telégrafo set them up.
- **Found.** A document says it, and the line says which and on which shelf.
- **Inferred.** No source says it. It is the room's step from lines that are found.
- **Nothing found.** The room has no page. Choices are offered, and what each does to Peter's work. Whichever is taken is entered in section 12 as invented.

The room looked nowhere new for this draft. It rests on the pages already read, which are listed in FOUNDING.md section 14. The rest of the Ericsson lookup is still owed, and three of the lines below might be found in it: 1, 5 and 8.

## What he measures himself

He is at a subscriber's test line in the exchange with a teleconectador and a machine on it, and his meter in the loop. These are numbers, so the room cannot leave them to his word.

| | What the meter shows | Mark |
|---|---|---|
| M1 | At rest, about 5 mA. | Found for the maker. Volume 45, page 12. |
| M2 | After the calling key, about 40 mA, and the meter's needle the other way round about four tenths of a second later. | Found for the maker. The same page. |
| M3 | On a call coming in: the needle the other way round, and 40 mA. | Found for the maker. The same page, of the called subscriber's line. |
| M4 | When the far end clears: the current gone for at most 150 ms, which his meter cannot show, then 5 mA the first way round. | Found for the maker. Volume 45, page 10. |
| M5 | The voltage across the open pair. **A** 60 V. **B** 120 V. | Nothing found. A is the German network's figure from the book the first answer was drawn from, and not this maker's. B is the voltage Peter drew his own loop for. Under A his 2N3440 and any reed contact stand it with room. Under B a reed contact needs a spark quench drawn and tried, and H2 costs a stage more. |
| M6 | Whether one wire of the pair is at earth. **A** Yes, the exchange's battery is earthed at one pole. **B** No. | Nothing found. A is the usual way of a telegraph battery. Under A the node cannot float on the pair without its box standing at the battery's other pole. Flores has refused H1 already, so A costs nothing new. |

## What he is told

| | Peter's question | What the engineer says | Mark |
|---|---|---|---|
| 1 | Does the teleconectador give her machine current off the line? | **A** Yes. The unit has a local key. With it down the machine works by itself on current from the unit, and the line stays at rest and can still be called. **B** No. The unit only joins the machine to the line. | Nothing found. Under A the node's place is between the unit and her machine, in the unit's loop and not on the Telégrafo's pair. It then needs no 150 V of its own, and sheet 4 loses eight parts. The unit and not the node meets the exchange. But the node must work at whatever current the unit gives, which is M5 and M1 again for that loop, and he measures them. Under B sheet 4 stands and the switch is as Peter drew it on `inside/line.txt`. |
| 2 | Is the current turned round at the called end too? | Yes. On a call coming in the exchange turns the current round and raises it to 40 mA. That starts the called machine's motor. | Found for the maker. Volume 45, page 12. |
| 3 | What does my end see when the far end clears? | A break of at most 150 ms. Then the current is turned back and falls to 5 mA. The motor stops. | Found for the maker. Volume 45, page 10. The motor is inferred. |
| 4 | What may the node do on the pair at rest? | **A** Nothing. A break at rest is a fault to the exchange, and a man is sent. **B** A break shorter than 150 ms is not noticed. **C** At rest the unit has the machine off the line, and nothing the machine or the node does reaches the pair. | Nothing found. The node prints its turn when the mains come back, call or no call. Under A that must be stopped: the node must feel the 40 mA before it keys, which is H2's second relay used by the program, and bytes. Under B a character has breaks of 20 to 100 ms and passes. C follows from 1A. On a line to CORFO there is no rest, and the question does not arise. |
| 5 | What does a caller read when the plant is on its own loop? | **A** DER, out of order. The pair is open and the exchange knows it. **B** ABS, if the unit has a key for it. **C** The call goes through, and the unit starts the motor. | Nothing found. Under A the plant is a fault on the Telégrafo's board every evening it forgets the switch. Peter's switch must then close their pair through a resistor and not open it. C follows from 1A: there is then no "own loop" on the pair at all, and Emilia's rule is kept by the unit's local key. |
| 6a | How is the time printed? | **A** New line, figures, four figures with a stop: 09.11. **B** The same with the day before it. | Nothing found. The letter already shows 09.11. Under either the first figure is taken as an item and the next kills the line, as Peter's trial 2 showed. Under B the day's figures and a space could stand first: `28 09.11` is not a turn either, since two figures run before the space. |
| 6b | What is a plant's answer-back, and who sets it? | The Telégrafo sets it in the machine when it is installed, and the subscriber cannot change it. Twenty characters at the most. **A** New line, the number, the name in letters: `40417 YARUR CL`. **B** The name first, then the number: `YARUR 40417`. | The twenty characters, fixed in the machine and sent with nobody at the keyboard, are found: the CCITT's F.60, as FOUNDING.md section 10 has it. Who sets them is inferred. The form is not found. Under A letters stand last and kill the line: Peter's trials 2 and 3. Under B figures stand last, after letters on the same line, which also kills it. Neither is Peter's worst case. His worst case is figures alone, and no answer-back the room can think of is that. |
| 7 | Can a plant's line be closed to every caller but one? | **A** Yes. The exchange can mark a group of lines that reach only each other. Any other caller reads NA. It is asked for in writing and costs a rent. **B** No. Any subscriber can call any other. **C** Not at this exchange today, and he will ask Sweden. | NA and its meaning are found for the maker. That the Telégrafo will sell it is not found. Flores has ruled no word from the caller and no third PROM. Under B the node can be keyed by any subscriber with its number, and that stands as an open risk on the gate page. |
| 8 | On a line to CORFO: who gives the current, how much, and what does the far machine do while my end is on its own loop? | The Telégrafo gives it at each end, 40 mA, all day. **A** With the plant's end open the machine at CORFO runs with no current: it prints nothing and its motor runs. **B** The Telégrafo's repeater holds the far end at mark, and CORFO sees nothing. | Nothing found for the current. A is inferred from Siemens' description, as the room already has it for her own machine on a dead loop. Under A CORFO's four machines chatter every hour a mill is on its own loop, and the clerk will say so. Under B they are quiet. |
| 9 | What does the party who did not clear see? | As 3. | Found for the maker. |
| 10 | Is a relay given? | **A** Yes. The Telégrafo issues its own telegraph relay with the unit, on rent, and its man fits it. He needs a drive of so many milliamperes from the node, and names it. **B** No. The subscriber brings his own, and it is tried at 500 V between contact and coil before it goes near the pair. **C** No relay and no contact. Only the Telégrafo's own machines go in its loop. | Nothing found. A is Flores's H3. B is H2, and the 500 V is invented. Under C the node meets the line only through her machine, and the line page is void. If A, the drive current is a number the room must be given or must invent. |
| 11 | Is the box passed? | **A** Yes, for the four lines to CORFO only, in writing, when he has seen it work on the test line. **B** Not this month: he wants a drawing first, and a second visit. **C** No. | Nothing found, and it cannot be. This is a person's choice. It is Christopher's alone. Under B no node is on a line before the gate, which Peter has already told Flores. |

## What hangs together

Lines 1, 4 and 5 are one choice. If the unit has a local key (1A), then 4C and 5C follow, sheet 4 loses its 150 V, and the node sits between the unit and her machine. If it has none (1B), then 4 and 5 are each open.

Line 10 decides between H3 and H2 as Flores ruled. Line 11 decides whether anything goes on a line before the gate.

## What the room would not put in his mouth

A price in escudos. Section 12 already has the tariff as not found.
Anything about the six plants in towns with no exchange. The letter has said it.
Anything about ENTEL's channels to Punta Arenas beyond the letter.
