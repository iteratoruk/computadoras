# Founding document: computadoras

computadoras is a retro-programming exercise. It picks a moment in the past, seals a set of machines at that moment, and builds something that could have existed then. It is done for fun, for memory, and to explore constraints that have been forgotten.

Two principles govern it. The machine refuses wherever it can, and a rule refuses wherever the machine cannot. Every rule names the departure from the period that it answers.

This document is the frame for the build. It says how decisions get made. The cast in section 2 is there to drive technical decisions. It is not character fiction.

Drafted on 20 December 2026 from the groundwork thread. No code existed when it was written.

Status markers: **[settled]** is agreed. **[proposed]** is a first offer and can be struck. **[open]** needs a decision. Only Christopher settles.

## 1. The frame

- **[settled]** This is historical fiction. Salvador Allende, Fernando Flores, Stafford Beer and Oscar Varsavsky appear as characters. Every other named person is invented. Nothing here is a claim about what any real person said or did.
- **[settled]** The scenario. It is November 1971. The government of a Latin American nation is running a fully socialist economy. It is short of hard currency and cannot buy large computers from the United States. It wants a networked computer system to manage supply, demand and distribution across the economy as a whole.
- **[settled]** "Cybersyn" is not a literal reference to the historical project. The three historical figures supply the shape and the desire, and the way the problem might have been seen at the time. Liberties in the setup are allowed where needed, and each is entered in the register in section 12.
- **[settled]** The core claim under test: the work can be done by a layered network of very cheap machines, given the right programming approach.
- **[settled]** The right programming approach has a period answer. Planning already exists on paper as an exchange of messages between a centre and enterprises: material balances worked by successive rounds (Montias, 1959) and two-level planning (Kornai and Lipták, 1965). No machine in the network ever holds the whole matrix. Each holds its own enterprise's norms and answers one small question per round.
- **[settled]** A "computadora" is the worker at the teleprinter. A "computador" is the machine. The repository is named for the workers.
- **[settled]** The factory node's user is an obrera at a teleprinter with no technical training. The node is designed for her.
- **[settled]** Honesty is a campaign, not a feature. The system cannot verify what it is told. The design's part is to make honesty easy and dishonesty visible: the plant sees what it sent.
- **[settled]** The country is Chile, by name, and the work is done in Santiago.

### The three rungs

1. **See.** Plants report. The system flags what is abnormal.
2. **Balance.** Planned supply meets planned demand for every good in scope.
3. **Optimise.** The best feasible plan is chosen. Distribution lives here as a transport problem.

**[settled]** Done means rung 2. Rung 3 is out of scope.

## 2. The cast

The cast is a decision frame. Each member stands for something in a technical argument, and refuses something.

| Member | Who | Stands for | Refuses |
|---|---|---|---|
| Thomas Delaney | b. 1946, Paris, to an English father and a French mother. English boarding school. Computer science at Manchester, among the first intake. Left a Berkeley PhD to come to Chile. Networks and distributed systems. The architect. Innovative and political, but mostly abstract and mathematical. | The protocol. The plan is a property of the network, and it must provably converge. | Anything that works by accident or only at today's scale. |
| Peter Hillier | b. 1946, England. Electrical engineering at a top UK university, then a Berkeley PhD, where he met Thomas. The hacker who can put anything together from seemingly nothing. Not outwardly political. A loyal friend and an extremely capable technician. | The bench. It runs tonight on the parts in the room. | Designs that need a part nobody has. |
| Armando Sepúlveda Cáceres | Chilean computer scientist, programmer, cybernetician and systems analyst. Concerned with process, flow and how things work. | The ground. What a plant can report, who keys it, what happens when the line drops. | Anything that only works if the data is clean and the staff are foreign. |
| Emilia Soto Díaz | A young literature student in Santiago. No official role. Young, radical, and the voice of Poder Popular in the room. | Who the system answers to. She is acceptance testing, political as well as technical. | A centre that can see or command where the base cannot see or refuse. |
| Sebastián Soto Díaz | A civil servant and economist at ODEPLAN. Emilia's older brother. | The plan. The norms, final demand, and what the numbers mean. Keeper of the matrix. | A balance that closes on paper and nowhere else. |
| Rolando Quintana Ferrer | b. 1940, Santiago de Cuba. Electrical engineer, University of Havana. Worked on memory and foreign parts-buying at the centre that built Cuba's first computer. A scientific attaché who travels between Havana and Santiago. | Sovereignty of manufacture. Build it yourself, from parts you can get, working from a book. | Anything that depends on a Californian supplier twice. |
| Marcela Aravena Ruiz | A young industrial engineer on Flores's staff at CORFO. The minister's delegate in the room. | The mandate. | Anything not yet ruled. |
| Stafford Beer | Consultant, hired by Flores. He sees this as the contract of his life. | Viability and autonomy. | He advises. He has no veto and never decides. |
| Fernando Flores | The minister who commissions the system. | Budget and delivery. The alliance is fragile and under attack at home and abroad, so sooner is better. | Any machine bigger or dearer than its tier needs. |
| Oscar Varsavsky | An occasional visitor. | Simulation: try the plan numerically and see whether it is viable. | |
| The Arthur Andersen contingent | UK programmers, engineers and consultants hired by Beer. Unnamed. | Orthodox data processing: one mainframe, batch, done properly. The house opposition. | The whole distributed idea. |

- **[settled]** The cast list is locked. Every name, background and seat in the table above stands. Nobody is added, renamed or removed without Christopher's word.
- **[settled]** Thomas and Peter are both in Santiago. They have friends and contacts in San Francisco.
- **[settled]** Chilean engineers, managers and testers are present and unnamed. Christopher names anyone who needs a name.
- **[settled]** Salvador Allende is off-stage. His one stipulation carries: the system must increase worker participation.

### How decisions get made

- **[settled]** Claude Code works as Peter inside the seal and as the room outside it. Christopher speaks as Flores, and is the final arbiter always.
- **[settled]** When Thomas and Peter disagree, Peter usually wins, because it is typically over a grand abstract idea that cannot be built.
- **[settled]** Flores's constraint is known to everyone on the project, tacitly. Thomas is not interested in questions of money.
- **[settled]** Flores's rule. Each tier gets the cheapest machine that does its job. A bigger machine must name the job the smaller one cannot do. Settled by Flores on 22 December 2026.
- **[proposed]** The delegate's rule. Marcela answers from this document. Whatever is marked settled, she may state. Anything proposed or open goes to Flores as a message, and waits for his reply.
- **[settled]** Armando's rule. Nothing ships that Chilean staff cannot rebuild in Santiago from period documentation.
- **[settled]** Emilia's rules. The node shows the plant its own figures, in Spanish, before anything goes up the line. The node still works with the line cut. Norms are changed locally, and the change is visible upward.
- **[settled]** Quintana and Beer appear at phase gates only.

## 3. The seal

A seal is a line that nothing inside the system may cross: no part, no document and no idea later than its date. This build runs for sixteen months and the available parts change underneath it, so the seal rolls.

- **[settled]** The seal is kept as milestone releases of this repository, one per phase gate. Each release pins three things: the emulator versions, a parts catalogue, and the library of period documents in force.
- **[settled]** The catalogue is enforced. A machine is assembled from catalogue entries. Asking for a part that is not in the current release fails at build time.
- **[proposed]** Release tags are `phase-0`, `phase-1` and `phase-2`.
- **[settled]** The story opens in the week of 12 to 15 November 1971.
- **[settled]** A release is dated at its gate. Phase 0's gate is March 1972. The catalogue is fixed when a phase opens, with the gate as its horizon. The tag is cut on acceptance. Ruled by Christopher on 20 December 2026.
- **[settled]** Flores took the gate out of phase 0 on Sunday 20 February 1972, at the end of week 14. Phase 0's release is dated that day. Phase 1 runs to the end of week 46, Sunday 1 October 1972, and its library runs to that gate. Ruled by Flores and by Christopher on 29 December 2026. The tag for phase 0 is cut on Christopher's word of the same day, after this document is put in order.
- **[settled]** The exercise ends when phase 2 is accepted, nominally March 1973. What happens to the country afterwards is outside the build.
- **[settled]** Two shelves. The library is what Peter may read: documents dated on or before the release. Witnesses are later documents that the room may use as evidence of what was true earlier. Peter never cites a witness. Ruled by Christopher on 20 December 2026.
- **[settled]** A later document may speak for what a person in the room would have known that week from his own office. Peter may not cite it. On that footing Sebastián knows which firms are in the social area at the end of 1971. Proposed by Christopher on 27 December 2026. Sebastián's page went to Peter's desk on it, on Christopher's word of the same day. Settled by him on 27 December 2026.
- **[settled]** A document dated only by year counts from the first day of that year. The doubt: such a document may have come out late in its year, after a gate that falls in the same year. Ruled by Christopher on 20 December 2026.
- **[settled]** A document dated only by quarter counts from the first day of that quarter. Ruled by Christopher on 20 December 2026. So the 1702A and the 4008 and 4009, dated to the last quarter of 1972, count from 1 October 1972. That is the Sunday that ends week 46. The record keeps week 47, the first whole week.
- In the phase 0 library so far: Intel's data sheet for the 1601, 1701, 1602 and 1702 of September 1971. Intel's MCS-4 data sheet of November 1971. The trade press to March 1972: Electronics, EDN, Electronic Design and Radio-Electronics. Texas Instruments' catalogue of 1971. Allied's catalogue for 1972, by the rule for a year. Teletype's handbook of 1965 and its Bulletin 215B of May 1971. Siemens' description of its Fernschreiber 100 of December 1964 and its operating instructions of March 1965. La Nación of Santiago, 1964 to 1970. The CCITT's White Book of 1968, volume II-B, which holds the telex rules.
- Witnesses so far: Intel's MCS-4 Users Manual of February 1973, Intel's price list of May 1973, the 1702A sheet in Intel's data catalogue of 1976, the CCITT telex rules of 1988, and the CCITT's telegraph alphabet in its texts of 1988 and 1993. For phase 0 the trade press after March 1972 is a witness too, and so is the CCITT's Green Book of December 1972.
- **[settled]** Each catalogue entry has a first week on sale, and the catalogue refuses the part before it. A document dated inside the phase may speak for a part that was on sale in the current week. It may not bring a part forward. Ruled by Christopher on 20 December 2026. The departure is in section 12.
- First weeks so far. Week 1: the 4004 and the 4002, announced for sale on 15 November 1971, the 1702, and every kind of TTL on Peter's first order, the 74123 among them, from Texas Instruments' catalogue of 1971. Week 47: the 1702A and the 4008 and 4009, taken from the first Monday of the last quarter of 1972. A dated source for week 47 is owed.
- Verified on 20 December 2026. The harness takes the week, and it refuses a 1702A or the 4008 and 4009 in week 1.
- Verified on the same day. A second record, `outside/catalogue/parts.toml`, holds the parts that are not PROMs. It has nineteen entries: the 4004, the 4002, eight kinds of TTL, five transistors and four diodes. Each rests on a dated document. `outside/order` checks an order against both records. What it refuses of order 1 is in section 10.
- **[settled]** A document dated only by month counts from its first day. Ruled by Christopher on 20 December 2026.
- **[settled]** The catalogue holds parts with a type number. Passives and hardware enter as classes, one dated source a class. A lot is an order line of a class. An order's week is the week its list closes. Ruled by Christopher on 20 December 2026.
- **[settled]** The LM309 and the 723 are admitted, on Peter's asking. Ruled by Christopher on the same day.
- **[settled]** A part named in a circuit that a dated document prints was on sale by that document's date. Ruled by Christopher on 21 December 2026.
- So in phase 0 Peter designs the node's bus logic himself, from the library. He does not copy Intel's board.

### Technical seal

The phase 0 row was settled by Christopher on 20 December 2026. The other two rows are still proposed.

| Release | Factory node may use | Sector machine may use |
|---|---|---|
| Phase 0 **[settled]** | The 4004 processor. The 4002 memory chip and the 4003 shift register. The original 1702 erasable PROM. Ordinary TTL. | A 12-bit machine on the PDP-8 pattern, 4,096 words, a teleprinter and paper tape. FOCAL in its 1969 release. It is built to the maker's plan from the maker's book: the logic of his serial PDP-8/S, from the maintenance manual. Havana built to the same plan from a booklet, and its machine is not copied. Settled by Christopher on 27 December 2026, on Flores's choice of the model. |
| Phase 1 **[proposed]** | As phase 0. | As phase 0. |
| Phase 2 **[proposed]** | As above, plus the 4008 and 4009 interface pair and the 1702A. All three date from the last quarter of 1972. | As above. |

- The 4001 is in no catalogue. It is a mask-programmed ROM, and using it means placing an order with Intel.
- **[settled]** Ordinary TTL means parts any vendor sells. Intel's bipolar parts are not in it. The 3205 and the 3404 are in no column of the table above. Ruled by Flores and by Christopher on 20 December 2026.
- **[settled]** The 8008 is in no catalogue. In November 1971 it is only theory, and nothing that is only theory gets bought.

### The PROMs in the catalogue

For each PROM: what an erased cell leaves at its pins, and what the processor reads from it through the logic of each release. The harness fills unprogrammed cells from `outside/catalogue/proms.toml`, which holds the same record.

| PROM | Releases | Erased, at its pins | Behind TTL bus logic | Behind the 4008 and 4009 |
|---|---|---|---|---|
| 1702 | Phases 0, 1 and 2 | Every output high | 00, no operation | FF, which is no instruction |
| 1702A | Phase 2 | Every output low | FF, which is no instruction | 00, no operation |

- The 1702 at its pins. Library: Intel's data sheet of September 1971, page 13. "Initially, all 2048 bits of the ROM are in the "1" state (output high)."
- The 1702A at its pins. Witness: the 1702A sheet in Intel's data catalogue of 1976. "Initially all 2048 bits of the 1702A are in the "0" state (output low)." A sheet dated on or before the phase 2 release is owed.
- TTL bus logic. Library: the MCS-4 data sheet of November 1971, page 7. "Logic "0" is defined as the more positive voltage." Peter's logic is to pass a level through without turning it over, so a high pin reads as 0. That logic is on paper only. Witness that Intel's board did the same: the Users Manual of February 1973, pages 56 and 88.
- The 4008 and 4009. Witness: the same manual, page 110. With the 4009, "programs should be coded with logic "1" = high level". So a high pin reads as 1.
- Verified on 20 December 2026. The harness fill follows the record for all four pairings, and a PROM that is not in the record is refused.

### Epistemic seal [settled]

Nothing inside the system may know more economics than the team could.

- The model of the economy is ODEPLAN's input-output table for 1962, published in 1968. It is not the truth about the economy. It is what the government believes about the economy.
- The planning literature: Montias on material balances (American Economic Review, 1959). Kornai and Lipták on two-level planning (Econometrica, 1965). Dantzig and Wolfe on decomposition. Varsavsky and Calcagno's 1971 volume on numerical experimentation, published in Santiago.
- The team may know Soviet and Eastern bloc research and technology. How much, and who carries it, is **[open]**. Whether they know of Glushkov's national network proposal, refused funding in October 1970, is **[open]**.
- Beer's ideas come from Beer in person. His book is dated 1972.

## 4. The purity rule

- Inside the seal: the programs that run on the factory nodes and the sector machines, in the languages those machines have.
- Outside the seal: git, the emulators, the line, the dice, the synthetic economy, and a test harness. The tests are from the future. The code is not.
- **[settled]** The line is the room, never the machine. The harness carries five-bit characters at 50 baud and can drop a line on request. It does no other work on the system's behalf.
- **[settled]** Three guards, because the wiring around the factory node's processor has to be written here, and a machine built by its own user marks its own homework.
  1. The processor core is someone else's, pinned and unmodified.
  2. Conformance is a period program nobody here wrote. The recovered Busicom calculator ROM is the first candidate.
  3. A second, independent emulator runs the work before any phase is called done.
- **[settled]** The pinned core is MAME's `mcs40`, at release tag `mame0289`. The second emulator is inside4004 by Patrick LeBoutillier. Ruled on 20 December 2026, after the survey in section 10.
- **[settled]** The second emulator is fetched at setup and never vendored. Its licence does not allow more. Ruled by Christopher on 20 December 2026.
- **[settled]** The sector machine is SIMH's PDP-8, pinned and unmodified, standing in for Santiago's own copy.
- **[settled]** The tree keeps the two sides apart as `inside/` and `outside/`. Ruled by Christopher on 20 December 2026.
- **[proposed]** Do not lean on an emulator quirk. Record it as a finding.
- **[settled]** When a program of Peter's runs, the room tells him what the page shows and what he pays to see at a pin. The room takes no trace of its own and does not look inside the node, because the room and Peter share a head. Settled by Christopher on 21 December 2026.
- **[settled]** `outside/trial` prints only what her page shows. It names no shift. It may show the keyboard lock, since she can feel it. Ruled by Christopher on the same day.
- **[settled]** The room may count the bytes of a listing, and the bytes that differ between two, to charge for them. It does not check a listing or run one before it is burned. Ruled by Christopher on the same day.
- **[settled]** A look at a pin is given by `outside/pin`, for the pins the room models and no others. Until the tool existed Peter could not be charged for a look. Ruled by Christopher on 22 December 2026, and built the same day. The pins are TEST at the 4004, the loop at the terminals, and the four pins of the port of U17. The rest is in section 10.
- **[settled]** Emilia at the machine is played by a fresh agent. It is started by way A, as the next line says, and is given the card and her keyboard through `outside/sit`, and nothing else: no listing, no sheet, no report of Peter's, no section of this document. It is briefed as a literature student who has not used the machine, who follows the card, and who also does what a tired worker would do. Her page is reported whole and her words as she gives them. Her trials are charged at the trial rate. Proposed by Christopher on 21 December 2026. What the room finds wrong with it is in section 10. Settled by him on 22 December 2026: the rule stands, and its limits are entered in section 12. Amended by him on 27 December 2026: a sitter is started by way A.
- **[settled]** A sitter is started the room's way A: a separate headless session in an empty folder, with only the card and a wrapper to her seat. Before her word counts the room reads her whole context back and shows Christopher that it holds nothing else. If way A cannot be made to work the room does not fall back to the Agent tool: Christopher sits. Thursday's sitting of week 6 counts for its pages, which replay. Her judgement of that day is not relied on. Ruled by Christopher on 27 December 2026. The command is `outside/sit`.
- **[settled]** `outside/seat` is accepted as her keyboard. Ruled by Christopher on 22 December 2026.

### Two voices

- **[settled]** Peter lives inside the seal and does not know he is emulated.
- **[proposed]** There are two voices from now on. They are never mixed in one statement.
- **[proposed]** Inside the seal Claude Code is Peter. It is Santiago, at the date of the release in force. The node is on his bench, the line belongs to the telephone company, and the parts came in a suitcase. He writes what runs on the machines, argues design with the cast, keeps the ledger and reports to Flores.
- **[proposed]** Peter knows nothing later than the seal: no emulator, no harness, no git, no checks, no dice, no spikes. He meets the dice only as events.
- **[proposed]** Outside the seal Claude Code is itself, unnamed: the room. The room pins and builds the emulators, writes the harness and the checks, makes the draws, and records findings about the emulation. It makes no design decision for the system and does no work on its behalf.
- **[proposed]** The same split applies to Christopher. Inside he is Flores: budget, delivery, design. Outside he is Christopher: emulators, pinning, licences, tooling, the repository.
- **[proposed]** Every report says at its top which voice it is in. Each question goes to the right one of the two.
- **[proposed]** Nothing inside the seal mentions anything outside it. A file under `inside/` names no spike, no emulator and no check.
- **[settled]** Spikes are rehearsals. Nothing run in one exists in the fiction. The node of spike 0 was only in the room.
- **[settled]** What is under `inside/` is paper on Peter's desk. He says "it ran" only when it ran on parts from stock.
- **[settled]** The campaign starts on Christopher's word. Its first event is the first suitcase. Ruled by Christopher on 20 December 2026.
- **[settled]** What the bench shows. Ruled by Christopher on 20 December 2026, with the two lines after this one. With a meter Peter sees a steady level on a pin. With an oscilloscope he sees a waveform on a pin. He sees no register, no memory cell and no program counter. He asks the room for a pin and a stretch of time, and the room answers for that and for nothing else. Beyond that he has what the teleprinter prints.
- **[settled]** The room has a model of few pins: the line in, the line out, and the processor's own pins as the pinned core gives them. For a pin with no model, such as a clock driver or a strobe in the bus logic, the room says that it looks as the drawing says. The board is taken as given.
- **[settled]** Before the oscilloscope is on the bench Peter has the meter only, and the room gives him no waveform.
- **[settled]** The room's node is built from Peter's sheets. Its clock, its sockets, what an empty socket reads, and its loop come from his drawings. Where a drawing and the rehearsal differ, the drawing wins. The node of 740 kHz stays as the rehearsal's. Ruled by Christopher on 20 December 2026.
- Verified on 20 December 2026. The room's node is built: `outside/wiring/banco.cpp`. It runs at 625 kHz. An empty socket reads 00. Two RAM chips sit on each of two lines and take their numbers from their kind. Her printer prints her own typing, and the node hears its own sending. The findings are in section 10.
- **[settled]** The room tests its node with programs that are not Peter's and do not do his job. No listing of Peter's runs anywhere until he has built his node and burned the PROM, in campaign time. Ruled by Christopher on 20 December 2026.

## 5. The stack

- **[settled]** Factory tier: a node built round the 4004. About 400 of them at full rollout, one for each teleprinter the state already owns.
- **[settled]** Sector tier: a home-built 12-bit machine on the PDP-8 pattern. About 25. It is built to the maker's plan from the maker's book. Havana built to the same plan from a booklet in 1970, and its machine is not copied. The line was under review from 27 December 2026 and is settled by Christopher on the same date, on Flores's choice of the model.
- **[settled]** The mainframes are off-stage. They remain in the fiction as ODEPLAN's and Arthur Andersen's territory. They are not emulated.
- **[settled]** A plant with no node yet has a teleprinter only. That is the interim state, not a design.
- **[settled]** There is one place where code is made. The sector machine hosts the assembler for the factory nodes.
- **[settled]** Santiago builds the logic of the maker's serial machine, the PDP-8/S, from its maintenance manual, drawn again in TTL, with a core memory of planes ordered through Havana. No parity. It runs the maker's tapes and FOCAL of 1969. Ruled by Flores on 27 December 2026. In the campaign it is Monday 17 January 1972. One Cuban source describes Havana's machine as following the slow serial 8/S.
- **[settled]** The toolchain in phase 0 is assembly by hand. The listing is the source. The PROM programmer copies bytes and never reads mnemonics. From phase 1 the sector machine hosts the assembler. Ruled by Flores on 20 December 2026.
- **[settled]** The node's teleprinter port, for phases 0 and 1. The line comes in on TEST. It goes out on bit 0 of the output port of the first RAM chip. A 1 means space on both. Reset leaves the line at mark. Ruled by Flores on 20 December 2026.
- What the port forecloses. TEST is the node's only input that costs no chips. Fifteen output lines are still spare on the four RAM chips. A second input needs a ROM port, and with PROMs a ROM port is built from TTL (section 10).
- **[settled]** The node has one input. It is switched between her teleprinter and the line. One loop through all three is refused, and so is a second input. Ruled by Flores on 20 December 2026.
- **[settled]** A hand switch on the box does the switching, for phases 0 and 1. The relay is put to Flores again at the phase 2 gate. Ruled by Flores on 20 December 2026. Both are priced in section 10.
- **[settled]** The node answers whoever is on its input in the same way. There is one protocol, for her and for the sector. Ruled by Flores on 20 December 2026.
- **[settled]** Her turn ends with +?. A line end separates figures and commits nothing. Ruled by Flores on 20 December 2026.
- **[settled]** Her turn ends at +?. A letter shift after it does no harm and is ignored. When the node gives the turn it follows the telex rule: it sends +? and then the letter shift. Ruled by Flores on 20 December 2026.
- **[open]** The message format, and how a node handles the five-bit telegraph code.
- **[settled]** For the first program only, and the format stays open. Ruled by Flores on 20 December 2026.
  - The node keeps what she types and prints it back. It refuses nothing. Emilia's rule gives her the check: she reads her own figure before anything goes up the line. Whether the node ever refuses her comes back to Flores at the phase 1 gate, with the pilot's count of slips.
  - The word is PRODUCCION. Not DE HOY: the node has no calendar, and after a cut line the figure may not be today's.
  - The last figure in the turn is the day's figure.
  - A turn with nothing in it asks the node what it holds.
  - The letter shift after +? is taken at seven bytes.
  - Power off is noted. It is not for the first program. Peter brings it to the gate with a price.
  - No word for an empty node yet. The bare word stands. The cells left in the PROM are Peter's room to mend a program that has never run. Ruled by Flores on 21 December 2026.
  - The node gives the turn when it starts. Her page then shows when the node has woken, and she knows that what it held is gone. Ruled by Flores on the same day.
  - Asking must never lose the figure. Ruled by Flores on 21 December 2026, on Armando's refusal.
  - Mend A is written now, in the first PROM: a character typed in letters when no figure is going is dropped. It is not the node refusing her. On this keyboard a figure cannot begin in letters, so nothing she could mean is turned away. Ruled by Flores on the same day.
  - Mend B is owed before the gate, in the second PROM: the figure being typed is kept apart from the figure held until her turn ends. A held figure may be the only copy while the line is cut. Peter says whether it is written before the first run or after. Ruled by Flores on the same day.
  - A card on the machine: yes. Ruled by Flores on the same day. It stands as proposed in `inside/node/tarjeta.txt`, and is settled when Emilia has sat at the machine with it.
  - Emilia's five changes to the card are taken. She writes the second card. Peter checks that it promises nothing the machine does not do. Ruled by Flores on 21 December 2026. The card is `inside/node/tarjeta-2.txt` and the check is `inside/node/tarjeta-2-check.txt`.
  - Mend A and the turn at starting are approved at 18 bytes and two and a quarter hours. Mend B comes after the first run and before the gate. Agreed by Flores on 21 December 2026.
- **[settled]** A break in the loop abandons a turn she has not ended, on Thomas's four conditions. The hand switch always counts. Ruled by Flores on 21 December 2026. The length of a break is what the telex service takes for a clearing signal, if the library has a figure. It has: 300 to 1,000 milliseconds of no current. The source is in section 10. Mend B is written on it.
- **[settled]** A line end drops the figure before it, at eight bytes. It is for the first program only, and the message format stays open. Ruled by Flores on 21 December 2026. It is the fourth writing, `inside/node/cifra-4.lst`.
- **[settled]** The card's two promises are the ministry's. They stand under the ministry's name, apart from what the machine does. The line that said too much is corrected. Ruled by Flores on the same day. The third card is `inside/node/tarjeta-3.txt`.
- **[settled]** Emilia sits at the fourth writing with the corrected card. Acceptance is hers, and then Flores gives his word. Ruled by Flores on the same day.
- Thomas's fourth condition, on a live line, is noted by Flores. It comes to the gate.
- **[settled]** A space with no figure going is dropped. The card also carries Emilia's line for a turn someone else left open, because the mend does not cover that. Ruled by Flores on 22 December 2026, on Emilia's condition 2. It is not yet written.
- **[settled]** The mend is the space and the letters together, 21 bytes and one erase. The ruling that the node keeps what she types is amended: the node keeps the figures she types. A letter is never part of a figure, and a space with no figure going is dropped. Ruled by Flores on 22 December 2026, on Peter's price in `inside/node/program-1-mend-c.txt`. Not yet written.
- **[settled]** On the bench the name after "Avise a" is Armando's. No card goes to a plant until that plant's own name is on it. Who that is belongs to the pilot. Ruled by Flores on the same day.
- **[settled]** Emilia writes the fourth card on her conditions 1, 3 and 4, the line from condition 2, and wish 9. Wish 6 waits on what the teleprinter does. Wishes 7 and 8 are held for the gate. Then she sits again, at the mended machine with the fourth card, and on her yes Flores gives his word. Ruled by Flores on the same day. The card is `inside/node/tarjeta-4.txt` and the check is `inside/node/tarjeta-4-check.txt`.
- Flores has asked for two proposals on paper: the message for the pilot, and the sector machine for thirty plants. They are `inside/pilot-message.txt` and `inside/sector-machine.txt`. Nothing is built, ordered or burned on them.
- Asked by Flores on 22 December 2026 and not ruled: that the node give the turn in figures, with no letter shift after its `+?`. He told Peter to stop if he found something wrong. Peter found something wrong and stopped. His page is `inside/node/program-1-turn-in-figures.txt`: eight bytes, and it opens the node to a figure key brushed between turns, which the next `+?` takes as the day's figure. The mend waits with it, since the three changes share one erase.
- **[settled]** Wish 6 stays off the card. The card says to wait while the machine writes, and gives the reason. The heading for `zb` waits on how the turn is given. Then Emilia sits again at the mended machine with the card as it then stands. Her first yes was given on a kinder machine than the Siemens, so this sitting is the one that counts, and on her yes Flores gives his word. Ruled by Flores on the same day.
- **[settled]** The pilot's message, ruled by Flores on 22 December 2026. Nothing of it is written until the first program is accepted.
  - The form is numbered. The item's name is not in the PROM. It is on a card that the plant writes in its own words and keeps by the machine, and a copy goes to the sector. No card, no report: Emilia's condition, taken.
  - The guards are the count of her turns printed with each figure, the sector asking twice and comparing, and the receipt. No check figure in the node.
  - The first item of a report is the plant and the day, keyed by her. The node has no calendar and the PROM is the same in every plant.
  - A figure is six characters. Sebastián fixes each unit so that the figure fits. The unit is printed on the plant's card and not keyed.
  - Words on her paper are not a stated reason for a third PROM.
  - Known and accepted for the pilot: the node holds one report. If the line is cut for a day and she keys the next day's figures, the earlier day is lost, and the sector sees the gap by the day and the count.
  - Owed from Peter: the message priced again as ruled, in bytes and in RAM, with what is still open in it, and the price of holding two days.
- **[settled]** The sector machine, ruled by Flores on the same day. The maker's handbooks and FOCAL's manual may be sought now, and are on the shelf at the start of week 9. Quintana may be asked Peter's four questions by letter. The letter goes by the embassy bag in week 6 and his answer is on Peter's desk at the start of week 9. Flores does not choose the model until both are in. Until then Peter sizes the assembler as far as he can and says what the two tapes need.
- Asked by Flores and not ruled: the date of the phase 0 gate. Peter owes one page on what must be true for the gate to be taken, and the earliest week each thing could be true. It is `inside/gate.txt`.
- **[settled]** The turn in figures is withdrawn. The node gives the turn as before, with its `+?` and the letter shift. The figure key is the catch that a sleeve or a noisy line does not make alone, and pressing it every time is the price of that. Armando's refusal stands: asking must never lose the figure. Ruled by Flores on 27 December 2026.
- **[settled]** The node does not answer `zb` typed in letters. An answer is how she knows a figure was taken, and silence cannot be mistaken for a yes. Ruled by Flores on the same day.
- **[settled]** The mend is written alone: the space and the letters together, 21 bytes and one erase. It is the fifth writing, `inside/node/cifra-5.lst`.
- **[settled]** The card says to press 1... before every figure, and what it means when the machine does not answer. Emilia adds the letters to the `zb` heading. Peter checks that each line is true of the machine in every case where it is silent: letters dropped, a turn not ended, and the mains. Ruled by Flores on the same day. The card is `inside/node/tarjeta-5.txt` and the check is `inside/node/tarjeta-5-check.txt`.
- **[settled]** Emilia sits at the mended machine with that card, and it is the sitting that counts. If her yes carries no condition on the machine, Flores's word is given and the first program is accepted. Conditions on the card she writes in herself, and Peter checks them. A condition on the machine goes back to Flores. Ruled by Flores on the same day.
- Asked by Flores and not ruled: whether the pilot's form, an item, a space and a figure, closes the door Peter found, so that the turn in figures could come back for the pilot. Peter's answer is in `inside/pilot-message-2.txt`: yes, if the node takes a turn only when it is whole in form and is silent otherwise, and not if it keeps whatever is typed.
- **[settled]** A stop at the bench does not stop paper. Ruled by Flores on the same day. The letter to Quintana is written on the Thursday of week 6 and goes in that week's bag. It is `inside/letter-to-quintana.txt`.
- **[settled]** Emilia's condition is met by silence: letters kill the line until a line key, and a space is no letter. Ruled by Flores on 27 December 2026, in his second message of that day. It is the first of Peter's four ways. One remedy serves every silence, and the sector's own turn begins with the line keys. It is the sixth writing, `inside/node/cifra-6.lst`.
- **[settled]** The sitting after it is the one that counts. If Emilia's yes then carries no condition on the machine, Flores's word is given. The sixth card is the fifth with her seven lines, and her line for the meantime is dropped. From now on the check of a card tries every case where the machine answers, as well as every case where it is silent. Ruled by Flores on the same day.
- **[settled]** The pilot's node takes a turn only when it is whole in form: one item, one space, one to six figures, or `+?` alone. Anything else is silence, nothing held is changed, and the card's remedy is the same. No word of refusal. Ruled by Flores on the same day. He had held it for the gate until slips had been counted. Emilia's two sittings gave `480?`, `32zb` and `4 50`.
- **[settled]** The pilot's message, ruled by Flores on the same day on Peter's open points. Keying a new day empties the report, so that a report is whole or absent, and her page must show that it has been emptied. The mark before the count is a sign from the figure case, and the full stop stands. The day is the day of the month, two figures, and a report held a month is accepted as a risk with the one report. `+?` alone prints the whole report. Any hand may key item 0 and the receipt can be typed at her own keyboard: accepted for the pilot, with the card's copy at the sector as the check. The number of items waits on the sector. The hand switch waits on Armando in the pilot.
- **[open]** The turn in figures stays open for the pilot until Armando has seen brushed keys tried on the pilot's program and Thomas has the proof on paper. Flores, the same day.
- **[settled]** A second node is approved, to $2,500 with the trip. Armando's people build it from the sheets, and nobody is added to the cast. The order carries at least two blank PROMs beyond the node's own. Ruled by Flores on the same day. It is order 2, `inside/order-2.txt`.
- **[settled]** The pilot sector is chosen by Flores from one page of Sebastián's: two or three candidates, and for each the plants, the rows of his table a plant touches, and how many items that makes. Ruled the same day. The page is not written. A draft is outside the seal.
- **[settled]** The first program is accepted as the sixth writing, `inside/node/cifra-6.lst`. It is not changed again, and everything further goes to the pilot's program. Flores's word, given on 27 December 2026 after Christopher ruled that Emilia's word counts. In the campaign it is Tuesday 28 December 1971.
- **[settled]** The break stands. A break is the loop changing hands, and whoever comes after it starts clean. Nothing is erased for it. Ruled by Flores on the same day.
- **[settled]** The seventh card is the card of the accepted program: the sixth with Emilia's seven lines of Monday, checked at the machine. `inside/node/tarjeta-7.txt`. Ruled the same day.
- **[settled]** Emilia's wishes. W1 and W4 are answered by the pilot's form. W2 is refused: the sector's own turn begins with the line keys. W5 is hers to try in the pilot. W3, the mains, is drawn as a sheet and priced on paper for the gate. Her four of Monday are priced and listed with the rest for the gate. Ruled the same day.
- **[settled]** The accepted program stays in the node until order 2's blank PROMs are on the bench. The pilot's program is written on paper until then, and is charged as writing. If Peter would do otherwise he says why before he erases anything. Ruled the same day.
- **[settled]** Way c shows her the report emptied: the old report is printed whole, and then the answer to the new day. Nothing leaves the machine without first being on her paper. If the program does not fit in two PROMs, Flores hears it before a byte is burned. Ruled the same day.
- **[settled]** The pilot sector is textiles: twenty plants in nineteen firms, under CORFO's committee for textiles and clothing. Phase 1 was settled at twenty to thirty plants, so twenty is the pilot. No branch has thirty. Ruled the same day.
- **[settled]** Six items a plant: cloth in metres, yarn in kilograms, fibre taken in, dyes and chemicals taken in, fuel, electricity. Sebastián fixes the units so that each fits six figures. Ruled the same day.
- **[settled]** From Monday 21 February 1972 item 6 of the form by hand is fibre used, as the store issues it to the floor, in kilograms. Electricity leaves the daily form: a mill reads its meter once a month. The sector keeps the fibre's sum between counts from fibre taken in and fibre used. A figure that will not fit six moves the unit up a step for every mill alike, and 999999 is never sent. Ruled by Flores on 29 December 2026.
- **[settled]** The lines of sections 3 and 5 marked as under review stay so until Flores chooses the model in week 9. Ruled by Christopher on 27 December 2026.
- They are settled. Flores chose on Peter's page of week 9, and Christopher settled the three lines on that choice on 27 December 2026.
- **[settled]** Item 0 of the pilot's message keeps the one space, so plant and day run together: `0 41728`. The form is one rule and the bytes are short. The card says how to read it, three figures of the plant and two of the day. Emilia says at her sitting whether a worker reads it. Ruled by Flores on 27 December 2026. In the campaign it is Monday 3 January 1972.
- **[settled]** Item 0 keyed when no day is held leaves what was keyed before it. Ruled the same day.
- **[settled]** The pilot carries spares at one in five. Peter says which parts he would carry more of than that, and why. Ruled the same day.
- **[settled]** Peter goes on writing the pilot's program. If it passes 500 bytes on paper he stops and tells Flores what he would take out. Ruled the same day.
- **[settled]** Accumulators are found in Santiago and paid for in escudos. Ruled the same day. What it rests on is in section 12.
- **[settled]** Sheet 6 is taken for the pilot in principle. If it can be built from the spares on the bench and two accumulators found in Santiago, Peter builds it in week 8 or 9 and tries it with the mains pulled many times. If it cannot, he says what is missing and it goes on the pilot's order. Ruled the same day.
- **[settled]** Marcela carries Peter's question to the telephone company: which of the twenty plants have telex, what stands between a plant's machine and the line, and what the line current is. Peter writes down exactly what he needs to know, on one page. The answer is on his desk at the start of week 10. Ruled the same day.
- **[settled]** The seventh card stands. Peter tells Emilia of the half line about the second line key, and she corrects it on the pilot's card. Ruled the same day.
- **[settled]** Flores said "the telephone company" loosely. Marcela takes Peter's page to whoever runs the telex. The answer is on his desk at the start of week 11, not week 10. Ruled by Flores on 27 December 2026. In the campaign it is Monday 10 January 1972.
- **[settled]** Peter says how many 1702s and 4002s the pilot carries beyond one in five, and prices it. Ruled the same day.
- **[settled]** Sheet 6 goes on the pilot's order, with a lamp that shows the accumulators are holding. The plant's own electrician tops them with water, and Armando writes that into the pilot. Ruled the same day.
- **[settled]** The handbooks and Quintana's letter are on Peter's desk on that Monday. He says whether the 8/S maintenance manual came, and at what price. He reads them and brings one page: which machine Santiago builds, from which books, with which memory, what runs on it, what it costs in packages as far as he can count, and what he cannot yet say, with what Thomas, Armando and Quintana's letter each push toward. Flores chooses the model from that page. Ruled the same day.
- **[settled]** Between times Peter goes on with the pilot's program on paper. Ruled the same day.
- **[settled]** CORFO's telex to four mills is, in the fiction, Flores's own act: the interim state made real, a teleprinter and a line before there is a node. The four are the pilot's first plants, and the textile committee's machine at CORFO is where the sector's end will sit. Peter learns of it on Thursday 20 January 1972, from the paper, and Flores confirms it to him that day. Ruled by Christopher on 27 December 2026. What it departs from is in section 12.
  - Correction. The bench and the desk were closed on Thursday 20 January. Flores confirms it to Peter on Thursday 27 January, when the desk opens. Ruled by Christopher on 28 December 2026. The line above stands as written.
- **[settled]** One of Armando's engineers goes to Havana. He leaves in week 11 and is back at the start of week 14. The ministry pays the fare in escudos. Peter writes in week 10 what he must bring back: what to see, what to measure, and what to ask to copy, the memory's drivers and amplifiers first. Ruled by Flores on 27 December 2026. In the campaign it is Monday 17 January 1972. Nobody is added to the cast.
- **[settled]** Peter sends for FOCAL's listing, up to $25 with the post. He does not send for a parallel machine's maintenance book: he is to name the job the serial machine cannot do, and Flores will hear it. Ruled the same day.
- **[settled]** The console's tape, five units or eight, waits for the listing. Ruled the same day.
- **[settled]** Peter counts the 8/S again, gate by gate, from the twelve sheets, as paper. Nothing is drawn in TTL yet. Ruled the same day.
- **[settled]** Item 0 as exactly five figures stands. Ruled the same day.
- **[settled]** The spares Peter proposed, 20 PROMs and 24 RAM chips, go into the pilot's bill. Flores rules on the bill at the gate. Ruled the same day.
- **[settled]** The post on the maintenance manual is allowed once. From now on a ceiling holds the post. Ruled the same day.
- **[settled]** When order 2 is on the bench, Peter burns the pilot's program on the blank PROMs and tries it. The accepted program stays in the first node. Ruled the same day.
- **[settled]** After the Telégrafo's answer in week 11, Peter brings the gate page up to date and proposes a week for the gate. Ruled the same day.
- Held under the open format, from Peter's page of week 3, as Emilia's objections to PRODUCCION. It is the planner's noun and carries no unit. A fresh figure and an old one print alike. The word does not say that the figure is still in the plant.

## 6. Scope and phases

**[settled]**

| Phase | Dates | Delivers |
|---|---|---|
| 0 | Nov 1971 to Mar 1972 | Stack settled. Toolchain working. One node working on the bench. |
| 1 | Apr to Sep 1972 | Rung 1 pilot. 20 to 30 plants in one sector report daily. The minister has yesterday's output, stocks and absences each morning, with no re-keying. Each plant sees its own figures first. |
| 2 | Oct 1972 to Mar 1973 | Rung 2 for one family of goods. Given a target for final output, the network returns what each plant must make and where the shortfalls are, overnight. |
| 3 | to Sep 1973 | Rollout toward 400 nodes. Outside the build. |

- Not delivered at any phase: optimal plans, prices, or routing of distribution.
- **[open]** Which sector runs the pilot, and which family of goods is balanced in phase 2.

### October [settled]

The truckers' strike of October 1972 is kept as a named scenario, not as narrative. Phase 1 is due in September, so October is the stress test of rung 1 and the argument for rung 2: plants reporting late, the sector machine working from what it has. "Half the lines down" stood here and is struck, by Christopher on 28 December 2026. No source has a telex or telephone line cut in October 1972: the roads were closed, and the lines carried the answer to it. The exam is `outside/exams/october-1972.md`, scenario R, by the record. It is written as scenarios in Emilia's seat. Any fiction about what it meant lives in its own marked section and is Christopher's to write.

## 7. The ledger

The ledger is what the project counts. Every scarce thing has a unit and a rule, and nothing is built before it is priced. **[settled]**

| Resource | Unit | Rule |
|---|---|---|
| Dollars | One ledger, ceiling $500,000 | Every purchase is priced before it is made. Peter keeps the ledger. |
| Processors | Courier consignments | Nothing is built from parts not yet in stock. |
| Program store | PROMs of 256 bytes, $160 each | Every feature is priced in PROMs before it is written. A node has four sockets, so **1,024 bytes** at most. They are filled as the job needs. |
| Node data | RAM chips of 40 bytes | Phase 1 node budget: four, so **160 bytes**, about twenty sixteen-digit numbers. |
| Line time | Seconds at 50 baud | Each plant gets a daily slot. Three minutes is about 1,200 characters. |
| Sector memory | 4,096 words | Whatever FOCAL leaves free is the whole budget. |
| Beer and Quintana | Visits | Phase gates only. |
| Programmer hours **[proposed]** | Hours at the hand programmer, about one for each PROM | Every PROM is priced in hours before it is programmed. |

Ruled by Flores on 20 December 2026:

- **[settled]** The ceiling stands.
- **[settled]** Four sockets, filled as the job needs. Flores pays for two PROMs a node without argument, for a third for a stated reason, and for a fourth on his word.
- **[settled]** Money is committed a phase at a time. Phase 0 and the pilot are priced. 400 nodes are not.
- **[settled]** The ledger carries prices from the library in force. A PROM is $160.
- **[proposed]** Programmer hours are in the ledger. An hour a PROM at the hand programmer is a scarce thing.
- **[settled]** Each phase has an allowance. Phase 0 has $4,000. The pilot's allowance is set at the gate. A purse cut falls on the next phase's allowance. The $500,000 stays as the ceiling on the whole. Ruled by Flores on 20 December 2026.
- **[settled]** The pilot has $12,000 and no more. Ruled by Flores at the gate, on 29 December 2026. The $2,000 that goes to Havana for the planes falls on it.
- The purse at the gate was cut by a tenth: request 0016, in section 10. By the line above the cut falls on the pilot's allowance, and Peter's ledger carries $10,800. That is the room's reading. Whether Flores's $12,000 was meant before the purse or after it is in section 13.
- **[settled]** Phase 0 carries one spare of each MOS part. Ruled by Flores on the same day.
- **[settled]** Test gear is borrowed, not bought. Armando finds it in Santiago. If no oscilloscope can be had, Peter goes back to Flores. Ruled by Flores on the same day.

**[proposed]** Every session opens with dollars left, nodes built, and parts in stock.

Hard currency is the only column that matters. Staff, lines and buildings are paid in escudos.

### The estimate behind the ceiling

Order of magnitude only. Most lines rest on one or two period prices and an estimate. Since Flores's ruling of 20 December 2026 this table commits nothing. It prices 400 nodes with four PROMs each, and neither is how money is now committed. Phase 3 is outside the build.

| Line | Basis | Dollars |
|---|---|---|
| Factory nodes, 400 | About $830 a node at the prices of early 1972, by the bill of materials below | about 330,000 |
| Sector machines, about 25 | About $2,000 in parts | 40,000 to 75,000 |
| Tools and spares | PROM programmer, test gear, 20% spares | 30,000 to 80,000 |
| Beer | Four ten-day visits a year at $500 a day | about 35,000 |
| British consultants | One contract on the historical scale | about 85,000 |
| Couriers and travel | A dozen return trips | about 15,000 |
| **Total** | | **535,000 to 625,000** |

With the node priced from documents and not from memory, the total is over the ceiling at both ends. The 1702 is the reason.

### One node: the bill of materials

Priced on 20 December 2026 for Flores. The table is the node with all four sockets filled. Each line is marked priced or estimated. Priced means a figure read in a document dated no later than March 1972, at the level of 100 to 999 pieces, since the buy is in hundreds. Estimated means no such figure was found.

| Line | Parts | Dollars | Priced or estimated |
|---|---|---|---|
| Processor | One 4004 | 30.00 | Priced. EDN, 15 January 1972. |
| Data | Four 4002s at 15.00 | 60.00 | Priced. The same notice. |
| Program store | Four 1702s at 160.00 | 640.00 | Priced. Electronics, 25 October 1971: "from $160 to $200 depending on model and quantity". |
| Bus logic | Three 7475s, two 7442s, one 7493, two 7403s, one 7400, one 7402, one 7404 | 13.71 | Priced. Allied catalogue for 1972. |
| Bus drivers | Six 2N2907s, four 1N914s, resistors | 2.75 | Priced, but for 50 cents of resistors. Allied. |
| Clock | About three TTL packages, a crystal, six transistors | 12.00 | Estimated. Not designed. |
| Reset, TEST and the port | Three transistors, a button, small parts | 2.00 | Estimated. Not designed. |
| Supplies, +5 and -10 volts | Transformer, rectifiers, two regulators | 30.00 | Estimated. Allied lists a 5 volt unit at 17.95. No unit for -10 volts was found. |
| Sockets for the nine MOS parts | Five of 16 pins, four of 24 | 11.21 | Priced. Allied. |
| Board | One etched board | 8.00 | Estimated. |
| Connector | One edge connector | 3.23 | Priced. Allied. |
| Line interfaces | One to her teleprinter, one to the line | 10.00 | Estimated. A guess. The parts are a lookup owed. |
| Input switch | One two-pole toggle. A relay with its driver is 2.85. | 1.17 | Priced. Allied. |
| Box and mains parts | | 5.00 | Estimated. |
| **One node** | | **about 830** | 762 priced, 68 estimated |

- The PROMs are $640 of the $830. One PROM fewer on a node saves $160. With two PROMs the node is about $510, and with three about $670.
- The ledger carried a PROM at about $35 until 20 December 2026. That was a recollection from later years. It now carries $160.
- The first node is bought in ones, not hundreds: $100 for the 4004, $50 for each 4002, and $160 to $200 for each 1702. With four PROMs that node is about $1,100. With two it is $740 to $820.
- The bus logic in ordinary TTL is $16.46 with its drivers. The earlier guess of $40 was too high.
- The Allied catalogue is for 1972. Its month of issue is not printed. It is in the phase 0 library by the rule for a document dated by year (section 3).
- The room's note, from witnesses. Peter may not use these. Electronic Design of 13 April 1972 reports the 1702 cut from $160 to $58 in hundreds, which would make the node about $420. That notice joins the library when phase 1 opens. Intel's price list of May 1973 has the 4008 and the 4009 at $15 each in hundreds. The pair would cost more than the eleven TTL packages it replaces.
- The room's note on Intel's own bus logic. Its eleven packages come to $12.31 without its three bipolar parts: 7400s and 7404s from Allied, a 9316 at $6.90 in ceramic, an 8234 "from $2.20". No price was found for the 3205 or the 3404. So Peter's eleven are dearer by $1.40 less the price of those three, which means they are cheaper.

### Phase 0 and the pilot

Priced on 20 December 2026 for Flores, from the phase 0 library. A range runs from the price in hundreds to the price in ones. Nothing has been bought.

| Line | Phase 0 | The pilot, thirty nodes | Priced or estimated |
|---|---|---|---|
| Nodes, two PROMs in four sockets | One, bought in ones: 740 to 820 | 15,300 to 20,300 | Priced, but for $67 a node of estimates. Thirty 4004s and sixty 1702s fall between the two quantities the notices give. |
| A third PROM on every node | 160 to 200 | 4,800 to 6,000 | Priced. |
| The hand programmer and an erasing lamp | About 200 | The same tools | Estimated. The data sheet lists the programmer's parts. They are not priced line by line. No price was found for the lamp. |
| Spares | One of each MOS part: 310 to 350 | One in five: 3,100 to 4,100 | Priced. Ruled for phase 0. Not ruled for the pilot, where one in five is the figure in the estimate above. |
| The sector machine | None | One: about 2,000 | Estimated. The figure in the estimate above. |
| A courier trip | About 1,250 | About 1,250 each | Estimated, from the same table. The number of trips is not known. |
| Test gear | Borrowed | Not ruled | Ruled for phase 0: Armando finds it in Santiago. |
| **In all, without test gear** | **about 2,500** | **about 20,000 to 26,000, and the trips** | |
| Programmer hours | 2 | 60, or 90 with a third PROM | |

- Phase 0 and the pilot together are under $35,000 with two PROMs a node. That is about 7 per cent of the ceiling.
- Phase 2 is not priced here.
- Phase 0's allowance is $4,000.

### Time

Settled by Christopher on 20 December 2026:

- **[settled]** Campaign time is counted in weeks. Week 1 is 15 to 21 November 1971. Week 19 ends on Sunday 26 March 1972, and that is phase 0's gate.
- **[settled]** Peter's bench has forty hours a week. A week ends when forty hours are charged, or when Peter says he waits.
- **[settled]** Peter's bench is Monday to Friday, eight hours a day. The plants' working week is left to the pilot. Ruled by Christopher on 22 December 2026.
- **[settled]** An order approved in week N is on the bench at the start of week N+3. A trip is booked at $1,250 until a period fare is found.

Settled by Flores on the same day:

- **[settled]** The trip falls on the allowance. The allowance stays at $4,000.
- **[settled]** A day at the bench is eight hours. Ruled by Christopher on 27 December 2026.
- **[settled]** Phase 0's allowance is raised to $5,300, for a stated reason: Armando's rule is not shown until other hands than Peter's have built a node from the sheets, and the bench has no blank PROM. Ruled by Flores on 27 December 2026. The lines above that give $4,000 stand as they were written.
- **[settled]** Peter decides any line under $25 himself, and reports it.
- **[settled]** A meter and a bench supply are on the bench from week 1, from Armando. The oscilloscope is a university laboratory's, and comes on loan from week 4.

- **[settled]** One teleprinter from the ENTEL store is on Peter's bench from the start of week 2, with whatever came in its crate. It costs no dollars. Ruled by Flores on 20 December 2026.
- Correction. The stock is the Telégrafo's. The machines were bought for it. The line above stands as written. Ruled by Christopher on 27 December 2026.
- **[settled]** Armando will have the mains transformers by week 4. Ruled by Flores on the same day.
- **[settled]** What is found in Santiago is paid for in escudos and is outside the dollar ledger. Peter's ledger lists it as found here. Whether a thing is found is Flores's to say. Ruled by Christopher on 20 December 2026.
- **[settled]** It covers mains transformers, and resistors and capacitors of the kinds a radio uses. The second rests on the radio-spares trade. Ruled by Christopher on the same day. What the page will bear is in section 10.
- **[settled]** Orders are written on the ministry's form from order 2 on: one line a part, the part's catalogue name first. Ruled by Flores on 20 December 2026.
- **[settled]** The trip stays at $1,250 until a fare for 1971 has been read. Ruled by Christopher on the same day.

The rates. Offered by Christopher on 20 December 2026 in place of Peter's own estimate, used for week 1, and settled by him on the same day after the room had said what was wrong with each.

- **[settled]** Writing: 8 bytes an hour, hand-assembled and desk-checked. A change is charged on the bytes that differ between the old listing and the new, with an hour as the least.
  - Bytes differ by address. A byte put in moves every byte after it, and all of them are charged.
  - Text and tables are charged as program.
- **[settled]** Burning: 240 bytes an hour, by the byte written, and five minutes to set up each PROM. Reading back is inside the rate. Erasing is ten minutes under the lamp, and then the whole PROM is burned again. A patch into unprogrammed cells is charged for its bytes only.
  - The rate is read from the 1702 data sheet. It has the write button held for at least five seconds a byte, and "approximately one hour" for all 256. Nobody has timed it.
  - Every byte takes. The departure is in section 12.
- **[settled]** Design: an hour for each package or discrete stage drawn. Building: half an hour a package, wired and checked.
  - A stage is one transistor with its passives, or one network with no transistor in it, such as the reset or a rectifier with its capacitor. A package drawn again is charged again. A copy costs as much as the first. In building, a stage counts as a package.
  - For the programmer, a bank of like switches or lamps is one stage. In building, every four switches or lamps count as a package.
  - Thinking that draws nothing is free. The departure is in section 12.
- **[settled]** What is on paper under `inside/` at the start of week 1 is free.
  - That was one listing of 57 bytes. The eighteen hours for the bus logic were rightly charged.

Offered by Christopher on 20 December 2026, and settled by him on the same day after the room had said what was wrong with each.

- **[settled]** Asking costs nothing. When Peter wants a part the catalogue lacks, he names it. The room looks for a dated source and its first week on sale, and Christopher admits it or not. It covers any part with a type number. A redrawing is charged like any drawing.
- **[settled]** Every order is checked by the harness against the catalogue before it goes to the courier: each line a catalogue part, each first week on or before the order's week. Sources for order 1's refused lines are owed before week 4 opens. Any line still refused then goes to Christopher before the suitcase is opened.
- **[settled]** No draw is made on the room's own number. For each draw the room commits and pushes a request that names the die, the odds and how a number maps to each face. Christopher then gives a number: six throws of a die, in order. The outcome is computed from the hash of the request's commit and his number, and logged. The tool refuses a request that is not pushed, and a second draw on the same request.
  - A request is known by its file.
  - A request may be withdrawn before its number is given, by a commit that says why, and never after.
  - One request a week names every draw of that week, and one number answers it.
- **[settled]** Which kind of 4002 the courier was sold is Christopher's to say when the suitcase opens.

Offered by Christopher on 21 December 2026 and used for week 5 at a flat quarter of an hour. Settled by him as amended on the same day. Week 5's trials stand as charged, and the new rate starts with week 6. Ruled again on 22 December 2026.

- **[settled]** A trial costs a quarter of an hour to seat and switch on, then the time at the machine, rounded up to the quarter. Moving the switch is inside the trial. Swapping PROMs starts a new one. Each pin looked at with the oscilloscope in a trial is a quarter of an hour more. Meter readings are inside the trial. Finding a fault at the desk is free, and its mend is charged as writing and burning.
- **[settled]** A sitting costs a quarter of an hour to seat, half a minute a turn, a second a key, and the printing at the machine's speed, rounded up to the quarter. Ruled by Christopher on 22 December 2026.
- **[settled]** One of Armando's men builds a node from the sheets at one and a half times Peter's building rate, since he did not draw it: three quarters of an hour a package or stage. The street closes his bench as it closes Peter's. His hours are not in Peter's ledger. Ruled by Christopher on 28 December 2026.
- **[settled]** An answer from Peter to the man who builds is charged at the time it takes: a quarter of an hour for a word, and the trial rate where it puts the board on his oscilloscope. Ruled by Christopher on the same day. The thirteen answers of week 10 stand as charged.
- **[settled]** A visit is charged at the hours it takes, with the going and the coming. The four hours of the morning at the exchange in week 12 stand. Ruled by Christopher on 29 December 2026.
- **[settled]** The clerk's time is counted at half a minute for each line read and a minute for each doubt. Her hours are not in Peter's forty. Ruled by Christopher on the same day.

### The two books

**[settled]** Ruled by Christopher on 20 December 2026. This section keeps the rules and the bill of materials. It does not keep the running state.

- Peter's ledger is `inside/ledger.txt`. It records what he sees: dollars, parts, hours, weeks and what arrived. It names no draw.
- The room's draw log is `outside/draws.md`. Each draw is committed and pushed on its own before Peter is told the outcome.
- The order Flores approved is `inside/order-1.txt`, as closed at the end of week 1. It was approved to $2,700, trip included.
- Peter's drawings of week 1 are the four sheets under `inside/node/`. They change the count in the bill of materials above: fifteen TTL packages, twenty-one transistors, one line interface and no edge connector. The table above has not been priced again in hundreds.
- Peter's paper of week 2 is sheet 5 of the node, the programmer under `inside/programmer/`, a second writing of the echo, and a price for the first program.
- A request for a draw is a file under `outside/draws/`. The first is pushed and waits for Christopher's number.

For scale: net reserves fell from about $378 million at the 1970 election to about $40 million by the end of 1971.

## 8. The dice

The project is played under fragile political and economic conditions. Part of the point is to adapt, improvise and live within constraints. If everything just works, Claude has merely been imported to 1971 and not much has been asked of it.

**[settled]** Four draws, each tied to a design pressure.

| Draw | When | Odds in phase 0 | What it forces |
|---|---|---|---|
| The suitcase | Each courier trip | Whole five times in six. Short by half once. | Building with fewer parts than planned. |
| The line | Each plant, each day | Down one day in twenty. | Nodes that hold their figures and catch up. |
| The part | Each node, each week | One chip dies in one node-week in a hundred. | Spares, and a node that can be repaired in Santiago. |
| The purse | At the gate out of phase 0 | Cut one time in six, by a tenth. | Re-pricing the next phase. |

- **[settled]** Odds start good and worsen by phase. Each phase's odds are opened at its gate. Christopher holds the rest. Peter does not know the odds at all. Ruled by Christopher on 20 December 2026. The flat odds that stood here before are struck.

**[settled]** The odds for phase 1, opened by Christopher at the gate on 29 December 2026. Peter does not know them.

| Draw | When | Odds in phase 1 |
|---|---|---|
| The suitcase | Each courier trip | Whole four times in six. Short once. Held a fortnight once. |
| The line | Each plant, each day | Down one day in thirty. Punta Arenas, one day in ten. |
| The part | Each node, each week | One chip dies in one node-week in fifty. |
| The street | Each week | Closed one week in four when the week is marked, and one in twenty otherwise. |
| An institution's answer | In the request of the week it is due | On 1 to 3 on time. On 4 a week late. On 5 a fortnight. On 6 a month. |
| The purse | At the gate out of phase 1 | Cut one time in three, by a fifth. |
| Dollars | When Flores asks | They exist one time in three. An asking refused is not made again that quarter. |

- **[settled]** From week 15 a week is marked by size or by nearness: ten thousand or more in the street in Santiago on a working day, or work stopped at one of the twenty mills, at CORFO, at the Telégrafo or across Santiago. Ruled by Christopher on 29 December 2026. The words of 22 December 2026 stand for the weeks to the gate out of phase 0. By the room's reading of `outside/calendar-1972-lookup.md` this marks eight weeks of phase 1: 16, 17, 18, 19, 22, 23, 37 and 43. Week 15 is not marked.
- **[settled]** Four rules for phase 1, as they stand under "The rules as they go to the gate" in `outside/phase-1-rules-draft.md`. Settled by Christopher on 29 December 2026.
  - The weekly question. It is the first item in Monday's La Nación that names one of the twenty mills, the textile committee or cloth, taken by page and then by column. An advertisement is not an item. With no such item, or no paper, there is no question that week. The system answers from what it holds on that Monday, and the answer is kept beside what the paper later showed.
  - The score. The sheets since the last gate are scored against the mills' truth with `outside/score`, by Christopher, who holds the seed. The room is told the counts.
  - One fixed sum, and the country's die. Flores sets one sum in dollars for the pilot at the gate. A die may grant more: it says whether the dollars exist that quarter. Flores chooses whether to ask, and an asking refused is not made again in the same quarter.
  - Whose interest it crosses. Every proposal put to Flores says whose interest it crosses, inside the coalition or outside it, and what they would be likely to do. Each such line says whether it is named from La Nación of that month, with its date, or reasoned out.

- Tests are seeded. History is not. A check uses a fixed seed so that it can be replayed. A campaign draw is made once, logged in the room's draw log, and never re-rolled.
- **[settled]** Each draw is committed and pushed on its own before Peter is told the outcome. Peter's ledger names no draw. Ruled by Christopher on 20 December 2026.
- **[settled]** The request for the next week is pushed with the report that closes a week. A number that arrives when no request is pushed and waiting is not used: the room pushes the request and asks for a fresh one. `outside/draw` refuses a number unless a pushed commit later than the request's own records the asking. Ruled by Christopher on 27 December 2026. Week 7's draw stands as made: a draw is made once.
- No peeking. Peter learns what is in the suitcase when it is opened, not before he plans.
- The draw is made in the room. These are events in the world, not in the machine, so the harness draws.
- There is no draw for people.
- **[settled]** The rule against draws for people covers the cast. The plants are the country: what a mill sends, shades, forgets, sends late or does not send may be drawn. Ruled by Christopher on 28 December 2026.
- **[settled]** From week 12 a turn is four weeks long. When a turn closes, the requests for the next four weeks are pushed together and Christopher gives four numbers, one for each. The room runs on, and stops only for a decision that is his. A die that depends on something not yet known goes into the next batch. Ruled by Christopher on 28 December 2026. What the room said is wrong with it is in section 10.
- **[settled]** A turn runs to the next gate or for four weeks, whichever is sooner. A number is worked out only when its week opens. A roll names a place in the list of what is seated, and the list is read when that week opens. An order inside a turn is a stop. Ruled by Christopher on 28 December 2026, on what the room said was wrong with four-week turns.
- **[settled]** Institutions outside the cast are the country, as the plants are. The Telégrafo, Havana, Sweden, ODEPLAN's office, the mills' managers and the parties may answer late, in part, or ask for something first. When an answer arrives may be drawn. What it says is settled by Christopher. Ruled by him on 28 December 2026.
- **[settled]** The die for when an institution's answer arrives, in phase 0. One die of six sides. On 1 to 4 the answer comes in the week it is due. On 5 it comes a week late. On 6 it comes two weeks late. It is rolled in the request of the week the answer is due. Settled by Christopher on 29 December 2026. The Telégrafo's relay is due in week 15 and Sweden's answer in week 18: his word of the same day. As first proposed the die stood in the request of the week after a letter was sent, one die for a week's letters. What the room said was wrong with that: the room says what counts as a question sent, a week's letters arrive together, and an answer that comes "in part" is not on the die. That last is what an answer says, and is Christopher's.
- **[settled]** A wrong day in the line of item 0 joins the mills' slips, from the next turn's paper. The paper of 7 to 19 February stands as made. Ruled by Christopher on 29 December 2026.
- **[settled]** From the next turn's paper the mills count their stocks every Saturday, and on other days by a habit drawn from the seed. A stock is sent only on a day it was counted. The paper of 7 to 19 February stands as made, with stocks every day. Ruled by Christopher on 29 December 2026.
- **[settled]** The line die falls on the four lines to CORFO from Monday 7 February 1972, at phase 0's odds: each plant, each day, down one day in twenty. Ruled by Christopher on 28 December 2026. The line that reads "no line draw before the pilot" below is overtaken by it: sending by hand is the pilot's beginning.
- **[settled]** The campaign began on Christopher's word on 20 December 2026. Its first event will be the first suitcase. No draw has been made, and none is made until Flores approves an order.
- **[settled]** A purse cut falls on the next phase's allowance. Ruled by Flores on 20 December 2026.
- **[settled]** In a short suitcase each unit is drawn separately, and arrives or does not at even odds. A unit that does not arrive is not paid for: the seller could not fill it. The trip is paid in full. A unit is one piece and a lot is one unit. Ruled by Christopher on 20 December 2026.
- The part draw covers every package on the node. That includes the eleven that put the PROMs on the bus, though the emulator has none of them.
- **[settled]** The part draw counts the packages seated when the week opens. A PROM seated during a week joins the next week's request. Ruled by Christopher on 21 December 2026.
- **[settled]** The bench node is not a plant. There is no line in phase 0, and no line draw before the pilot. Ruled by Christopher on the same day.

Feasts. Proposed by Christopher on 21 December 2026, and settled by him with amendments on the same day, after the room had said what was wrong with them. That is in section 10. They start with the request for week 6. Weeks already charged stand.

- **[settled]** The bench sometimes closes for a feast. A closed day takes eight hours from the week. Nothing is built, written, burned or tried, and nothing is charged. The courier is not affected.
- **[settled]** A feast closes the desk as well as the bench. No paper is dated in a week closed by a feast. Ruled by Christopher on 27 December 2026.
- **[settled]** Three kinds.
  - Feasts on the calendar: public holidays and the days around them, from the library. No draw. There is no calendar feast in phase 0: the room found none on a working day.
  - Milestone feasts: when the first program is accepted, and when the gate is accepted. The first follows Flores's word that the first program is accepted, not the trial. Three days, and one die for more. The feast is taken at the start of the following week, with its die in that week's request.
  - The street: one more die in each week's request. A marked week has higher odds. Three days, and one die for more.
- **[settled]** A marked week is one with people in the street or work stopped in Santiago on a working day. The words are Christopher's, of 22 December 2026. The room reads it from the library. To the gate that marks weeks 6, 7, 8, 10, 18 and 19.
- **[settled]** A feast runs over working days in a row. In a marked week it starts on the event's own day, in an ordinary week on Monday. It may run into the next week.
- **[settled]** Feast days that overlap are counted once. Ruled by Christopher on 22 December 2026.
- **[settled]** The team keeps Christmas. The bench is closed on Friday 24 December 1971, on Christopher's word and with no draw. Ruled on 22 December 2026. Week 6 has thirty-two hours.
- **[settled]** The die for more: 1 to 3 is three days, 4 or 5 is four, 6 closes the week.
  - A six for more is five working days in a row from the feast's first day. So a closing that begins on a Thursday runs to the Wednesday after. Ruled by Christopher on 28 December 2026, on the room's reading of week 10.
- **[settled]** Phase 0 odds for the street: 1 in 20 in an ordinary week, 1 in 4 in a marked week. Peter does not know them.
- **[settled]** No draw decides what a person chooses or whether a person succeeds. The feast is a draw on the country.
- **[settled]** The calendar is built from La Nación for the weeks to the gate: the public holidays, and each dated political event with the date of the paper that announced it. The room marks the weeks. Peter knows a holiday in advance, and an event only from the day the paper announced it. It is `outside/calendar.md`.
- **[settled]** Peter may ask Marcela what is on the calendar, and plan round it.

## 9. The first thing to build [settled]

One factory node on the bench. Settled by Flores on 20 December 2026. The last three lines were added by Christopher on 21 December 2026.

```gherkin
Scenario: She enters the day's figure
  Given a factory node built from the phase 0 catalogue
  And it has no more than two PROMs, and four RAM chips
  And a teleprinter is on its line at 50 baud
  And her teleprinter prints what she types as she types it
  When the computadora types the day's production figure and ends her turn with +?
  Then the node prints nothing until her turn has ended
  And the node prints the figure back to her in Spanish, once
  And the figure is still in the node after the line is cut and restored
  And the whole program fits in 512 bytes
  And a turn with nothing in it leaves the figure as it was
  And +? typed without the figure shift leaves the figure as it was
  And a turn she has not ended leaves the figure as it was
```

It is the smallest thing that puts Emilia in the operator's seat, exercises the ledger, and tests all three of her rules that a single node can test.

## 10. What is already known

Spike 0 has run. Spike 1 was closed by a ruling, and nothing was run for it. No other spike has run. Outside spike 0 the groundwork is still reading, not proof.

### Spike 0: the loop on a factory node

Run on 20 December 2026. **Verified** means it ran here on that day. **Finding** means it was read in a source or seen in passing, and nothing yet rests on it.

One command, `outside/spike0`, boots the machines with no screen and exits non-zero on failure. `outside/emulators/build` makes the emulator it needs.

#### The survey

Seven 4004 cores were read before one was pinned. All of this is finding: none of the refused cores was run.

| Core | Licence | Language | Why it was taken or refused |
|---|---|---|---|
| MAME `mcs40` | BSD-3-Clause | C++ | Taken. A true 4004 with a TEST line, an exact clock and speed to spare. |
| inside4004 | CC BY-NC-SA 4.0 | Python | Taken as the second emulator. It models the 4001, 4002 and 4003 as chips. It is expected to be slow. |
| OpenCores `mcs-4` | CC BY-NC-SA | Verilog | Held in reserve. Translated from Intel's schematics and proven in an FPGA. Its host was down and no Verilog simulator is in the room. |
| MCS4_SYSTEM | CC BY-NC-SA 4.0 | Verilog | Not needed. A fresh design, proven in silicon. Needs a Verilog simulator. |
| i40xx-emu | MIT | JavaScript | Refused. It is a 4040 with a seven-level stack. It has no TEST pin and no ROM ports. |
| Pyntel4004 | MIT | Python | Refused. It does not count machine cycles, so it cannot time a bit. |
| lpg2709 | MIT | C | Refused. One ROM port for the whole machine, and its own notes say it does not follow the 4004 strictly. |

#### The pinned core

- Verified. MAME is fetched at tag `mame0289`, commit `f34f02505e32c1993c6a782b6814232cbfc74e36`. The build checks the commit and stops if any pinned file has been edited.
- Verified. The core cannot be lifted out of MAME's framework. The pin is the whole MAME tree, built as one binary that holds two machines: MAME's Busicom calculator and our node.
- Verified. Our wiring is laid beside the pinned tree as untracked files, through MAME's own route for a custom build. No tracked file is touched.
- Verified. The first build took about five minutes on sixteen cores. It needs the SDL2 development headers.
- Verified. The node runs at 150 to 180 times real time on this machine, by MAME's own count. A three-minute line slot takes about one second.
- Finding. The core is a true 4004: a three-level address stack, a TEST line, and eight clock periods to the machine cycle.
- Finding. MAME has no 4001, 4002 or 4003. A machine's store, RAM and ports are address maps written in its own driver. So the node's store, RAM and port are our wiring, about thirty lines of it.
- Quirk, verified. Run with no screen, MAME ignores a polite signal to stop. The harness kills it. Nothing leans on this.
- Quirk, finding. The core's author notes two doubts about what is on the bus at X1 and X2 outside SRC and I/O. Nothing here watches the bus.

#### The node as wired for the spike

- Verified. Four PROM sockets of 256 bytes at 000 to 3FF. Four 4002s on CM-RAM0. A 740 kHz clock, so one bit at 50 baud is 1,850 machine cycles.
- Verified. The teleprinter port costs no chips at the processor. The line comes in on TEST. It goes out on bit 0 of the output port of the first 4002. A 1 means space on both. Reset leaves the line at mark. This wiring was settled for phases 0 and 1 on 20 December 2026. See section 5.
- Verified. The far end of the line is MAME's own serial receiver, set to 50 baud, five bits and one and a half stop bits. Somebody else's part judges our timing.
- Not done. The parts catalogue is not enforced. No release exists yet and the technical seal is still proposed. The spike's node was not assembled from catalogue entries.

#### The test program

- Verified. `inside/node/eco.lst` was assembled by hand, with its bytes beside its mnemonics. It costs 57 bytes of one PROM, five RAM characters and one level of the stack.
- Verified. It takes a character in from the line bit by bit, keeps each bit in RAM, and prints the character back. All 32 five-bit characters come back right. It assumes no telegraph code.
- Verified. The serial timing is all software. No part outside the processor and one RAM chip is used.
- Verified. The echo still works with the bit delay 7.4 per cent long or 7.4 per cent short. The edge was not looked for.
- Verified. The node is deaf while it prints. Three characters typed with no pause came back as one right, one wrong, and then nothing. This bears on the message format and on the scenario in section 9.
- Verified. The check can fail. With one byte of the program changed, 31 of 32 characters came back wrong.
- Finding. It was noted for spike 5, which has since been struck. A driver that takes in and sends out one raw character is 57 bytes, under 6 per cent of the node's store. Code conversion, decimal input and storage are not in that figure.

#### Conformance

- Verified. The Busicom 141-PF program is in the tree: five ROMs, 1,280 bytes. The bytes were read from the listing at 4004.com. Every ROM matches the SHA-1 that MAME's own driver carries.
- Verified. The listing's legal notice says the original binary is not a copyrighted work and may be freely distributed. Its commentary is CC BY-NC-SA 2.5. The bytes are in the tree and the commentary is not. See `outside/conformance/busicom/PROVENANCE.md`.
- Verified. On the pinned core the calculator prints the square root of 2 as 1.4142135623730, 85 times 72 as 6120, and 123 plus 456 as 579. The first is the worked example in the listing's own notes.
- Verified. This proves the core as built here. The calculator's keyboard, printer and memory maps are MAME's, not ours. It does not exercise the node's maps or its line. The echo check does that, and the echo check is our own homework. The second emulator is still owed.
- Verified. Three sums do not reach every byte. One bit flipped at 450 stopped the square root. One bit flipped at 120 or at 310 changed nothing.
- Finding. The listing's notes say the program never uses WPM or DCL. Conformance says nothing about either.
- Quirk, finding. MAME's printer drum turns four times slower than the notes say the real one did: 112 milliseconds a sector against 28. Its shift registers move on a level, not an edge. The paper is read through MAME's saved-state window, so MAME is not edited.

#### Not done

- The second emulator has not been run. That is spike 4.
- Unfilled PROM cells and empty sockets read as 00 here, which the 4004 takes as no operation. An erased 1702 has since been looked up, below. An empty socket has not.

### Spike 1: the phase 0 toolchain

Closed by ruling on 20 December 2026. The ruling is in section 5. Nothing was built for it.

- Verified. The harness already works this way. It takes the address and the bytes to the left of the bar and never reads a mnemonic. `inside/node/eco.lst` went through it in spike 0.
- Not done. Nothing checks the mnemonics against the bytes. If the two disagree, the bytes run.
- Finding, from the library. The 1702's own data sheet of September 1971 gives a programmer that can be built from it: a circuit, a parts list and a board layout. Eight switches set the address and eight set the byte. A button writes it, held for five seconds. Lamps read it back. "Programming takes approximately one hour" for one PROM.
- Finding, from the library. The same sheet gives Intel's tape format: for each byte a B, eight letters P or N, and an F. P leaves a high level at the pin and N a low one. Intel's 7600 programmer takes the tape in eight-bit code or as "the narrower 5 bit Telex tape", and a pattern "may be sent in on a Telex".
- Finding, from the library. The MCS-4 data sheet of November 1971 calls the more positive level 0. So behind logic that does not turn a level over, a 1 in the listing is an N and a 0 is a P.
- So the hand toolchain can be rebuilt in Santiago from two data sheets. At an hour a PROM, a node is two to four hours at the switches, and a pilot of thirty nodes is 60 to 120 hours.
- Finding, from a witness. Intel's later programming system works the same way and adds addresses and a read-back with four tries. It is a SIM4-01 or SIM4-02 board with a programmer card, worked from a Teletype at 110 baud. (MCS-4 Users Manual, February 1973, pages 82 to 89.)

### After spike 0: corrections and lookups

Worked on 20 December 2026, after the rulings on spike 0.

#### The PROMs on the bus: the witness

All of this is finding. It was read from Intel's MCS-4 Users Manual of February 1973, pages 56 to 69. Nothing was run and nothing is modelled. The manual is a witness. The room may weigh Peter's design against it. Peter may not cite it.

- A 4004 puts its twelve-bit address on four bus lines in three steps. It takes the byte back in two. The bus is at MOS levels. A 4001 does all of this inside itself. A 1702 does none of it.
- Intel's SIM4-01 board is the period answer. It holds one 4004, four 4002s, four sockets for 1701s or 1702s, and 28 other packages: 37 in all. The count was made from the schematic (figure 19) and agrees with the board drawing (figure 20).
- Eleven of the 28 put the PROMs on the bus. A 9316 counter and a 3205 decoder tell the eight steps of the cycle apart. Two 3404 six-bit latches hold the address. An 8234 gates the byte back four bits at a time. Three 7400s and three 7404s make the strobes, the chip select and the levels. Six transistors and four diodes drive the bus.
- Thirteen more make the ROM ports a 4001 would have had: four in and four out. The node as ruled uses none of them.
- Four more make the clock, reset and TEST signals, with eight transistors. Every 4004 machine needs a clock, with PROMs or without. The emulator gives the node its clock as a number. These parts are in no price yet.
- The split into three groups is a reading of a scanned drawing, and some packages are shared between groups. The total of 28 is firm.
- Two part numbers on the drawing, 3003 and 3060, were not identified. Both are in the ROM port group.
- Intel's own count agrees. The 4008 and 4009 "can replace more than twelve packages of standard TTL logic in systems similar to either the SIM4-01 or SIM4-02" (page 61).
- The 3205 and the 3404 are Intel's own bipolar parts, not 7400-series. They have since been ruled not ordinary TTL. See section 3.
- The board carries Intel's own teleprinter interface. Data goes out from bit 0 of the port of RAM chip 0, through one transistor. Data comes in to TEST, to catch the start of a character, and to a ROM port, to read the bits (page 59 and figure 18). The node's port as ruled is the same, less the ROM port. Intel's is drawn for a Teletype at 110 baud, not for a telex line.
- The source is dated February 1973, which is later than the phase 0 seal. When the SIM4-01 was first sold was not found.

#### The board on paper

Peter's own count, made from the library alone: the MCS-4 data sheet of November 1971 and the 1702 data sheet of September 1971. It is a count on paper. No drawing has been checked, no margin worked and nothing built.

What the data sheets ask for:

- The 4004 sends the address in three steps of four bits, A1 to A3, and takes the byte in two, M1 and M2. SYNC marks the start of each cycle of eight steps.
- The more positive level is 0. With the supplies at +5 and -10 volts, a 0 on the bus is near +5 and a 1 is below ground, so TTL cannot drive the bus or be driven by it without a part between.
- The 4004 holds a 0 through as much as 250 ohms. A stiff resistor pulling the bus down would fight it, so the pull-down has to be switched on only while the PROMs answer.
- A static 1702 gives its byte within 1 microsecond of the address and within 900 nanoseconds of chip select. The top address bits arrive one step before the byte is wanted, and a step is 1.35 microseconds. The margin is thin.

The bus logic, in parts any vendor sells:

| Job | Parts |
|---|---|
| Bring the four bus lines and SYNC to TTL levels | One 7404 and five resistors |
| Count the eight steps from SYNC | One 7493 |
| Tell A1, A2, A3, M1 and M2 apart | One 7442 |
| Make the latch strobes, and odd gates | One 7402 and one 7400 |
| Hold the twelve address bits | Three 7475s |
| Pick one PROM of four from the top four bits | One 7442 |
| Gate the byte back, half at M1 and half at M2 | Two 7403s, open collector |
| Drive the bus at MOS levels | Four transistors, two more for the switched pull-down, four diodes, resistors |

- Eleven packages and six transistors. A high pin reaches the bus as a high level, so an erased 1702 reads as 00.
- Not designed: the clock, the reset, the supplies, and the two line interfaces. They are in the bill of materials in section 7 as estimates.
- The room's note, from the witness: Intel's board also spent eleven packages and six transistors on this job. Three of Intel's eleven were its own bipolar parts. None of Peter's are.

#### The node's one input: a relay or a hand switch

Priced for Flores on 20 December 2026. Nothing was built. Ruled since: a hand switch for phases 0 and 1, and the relay is put to Flores again at the phase 2 gate. See section 5.

| | Hand switch on the box | Relay worked by the node |
|---|---|---|
| Parts | One two-pole toggle | One two-pole relay, a transistor, a diode, a resistor |
| Dollars a node | 1.17 | 2.85 |
| Dollars for 400 nodes | about 470 | about 1,140 |
| Program bytes | None | About ten. An estimate: nothing is written. |
| Output lines | None | One of the fifteen spare |
| Supply | None | About 80 mA while it is pulled in |
| The part draw | Barely | One more part that can die |
| Who chooses | A hand in the plant | The program |

Both prices are from the Allied catalogue for 1972, at 100 pieces. The money does not decide it.

- Whoever holds the switch decides who can start. The node cannot hear a call from the side it is not on.
- With the hand switch the node cannot know where the switch stands. No input is left to read it with. It has to answer whoever is there in the same way.
- The second pole takes the node's output across with its input. A second output line would do the same for no parts.
- From the bench: the hand switch is one part and no bytes. It needs no supply and no program.

What Emilia would make of it:

- She would take the hand switch. The line reaches the node only when a hand in the plant puts it there. Anyone in the room can see where it stands. No program and no message from the centre can move it. It is her rule made of metal.
- She would ask whose hand it is: the worker's or the manager's.
- She would refuse a relay that the line can ask for. She might accept a relay that moves only after +? from the plant, with a lamp to show it.

What Thomas would make of it:

- He would take the relay. Rung 2 is rounds of questions overnight, and nobody stands at 400 switches overnight.
- A switch left wrong looks exactly like a dead line. The plan would then rest on 400 people remembering.
- With the relay he can state a rule and prove things about it: the node is on the line from her last +? until the sector lets it go.
- Against him: a switch thrown at the end of the shift and back in the morning keeps the same rule. The line is not always there, so the protocol has to stand a missing plant in any case. He would answer that it is one more way to go missing, and that it grows with the number of plants.

A relay with a hand switch in series, so that the plant can always cut the line, is both parts and about $4. It was not asked for and is noted only.

#### Thirty nodes at once

`outside/thirty` boots one node, then thirty together, the size of the phase 1 pilot. It types all 32 characters at each. Run three times on a machine with sixteen processors.

- Verified. Thirty nodes are up and on the line in 0.7 seconds. One alone takes 0.12.
- Verified. Each of the thirty echoes 32 characters in under 0.4 seconds. That is 9.6 seconds of line time, so each still runs about 25 times faster than life. One alone runs about 160 times faster.
- Verified. Each node holds 44 MB. Thirty hold 1.3 GB by the plain count. Most of that is one copy of the emulator shared between them. Counted once, the thirty take about 340 MB, or 11 MB each.
- Verified. All thirty echoed correctly, three runs out of three.
- Verified. Every process runs flat out and keeps its own time, as the two speeds above show. Nothing ties thirty clocks together. That is for spike 3.

#### How a telex line is worked

All of this is finding. Nothing was run. The CCITT text read is the 1988 edition of Recommendation F.60. The edition in force in 1971 was not read. How Chile's lines were worked in 1971 was not found.

- One loop can be shared by both ends. In the simplest arrangement the keyboards and printers of both machines are in series on two wires, with one current source. (Crypto Museum, telex page.)
- On such a loop the operator's own machine prints what she types, and so does the far one. Nothing has to be sent back to her.
- On such a loop only one end sends at a time. Each waits until the other has finished.
- Other arrangements keep sending and receiving apart on four wires. Then two ends can send at once, and a machine prints its own typing only if it is wired to.
- Turns are taken by convention, not by the machine. In a conversation each party ends its turn with +? and the other then sends. (F.60, annex A, A.1.4.)
- The end of a message is a + on a new line. (A.2.2.)
- "Who are you?" is one character, figure-shift D. A machine that receives it sends its answerback by itself, with nobody at the keyboard: twenty characters fixed in the machine. (F.60, 3.4.2 and 3.4.3, and A.3.7.)
- The caller takes the answerback before the message, to know who answered, and again after it, to know the line held. (A.1.1 and A.2.2.)
- A mistake is struck out by typing X five times after the wrong word. (A.3.5.)

Chile's teleprinters, looked up on 20 December 2026 because the ruling on her turn rests on them:

- Finding, from the library. The state's telex equipment was bought from Siemens of West Germany. La Nación, 1 February and 4 August 1964. Correos y Telégrafos held the telex monopoly, and the national network was opened on 29 January 1970. La Nación, 2 March 1965 and 30 January 1970.
- Finding, from a witness. The model is named once, in 1980: a tender for spares for "teleimpresores Siemens T 100". El Cronista, 16 May 1980.
- Not found: the make of the 400 machines in store. That they are the same Siemens machines is likely and is not sourced.
- Verified by reading the chart. Siemens' own description of the Fernschreiber 100, December 1964, figure 8, gives the international alphabet: + is the figure of Z, ? is the figure of B, and "who is there?" is the figure of D. Only the figures of F, G and H are left to each country.
- Finding, from the same description. The full keyboard of four rows has keys of their own for + and ?. The narrow keyboard has them on Z and B. Which one Chile had was not found. No Spanish keyboard or type chart was found either.
- Finding, from the same description, page 7. The machine works at 50 baud on 40 mA and 120 volts, and prints 69 characters to the line.
- Finding, from the library. Siemens' operating instructions of March 1965 advise ending a message with +++.
- Verified by reading the page. The end of a turn is in the telex rules of the day. CCITT Recommendation F.60, annex 1, paragraph 13 h, in the White Book of 1968, volume II-B: "he sends the signs + ?, followed by "letters", thus indicating to the correspondent that the latter can transmit in his turn." So her mark rests on the library and not on the witness of 1988.
- Finding, from a search of the same books. The same words are in the editions of 1960 and 1964, and in the Green Book of December 1972, which is a witness. The mark is in the operating procedure and not in the list of code words.
- The rule adds a letter shift after +?. The ruling on her turn does not.
- So the keys are there on the machines the state bought. The ruling on her turn holds as far as the machine goes.

What this bears on:

- The node is deaf while it prints. On a shared loop that is how every exchange goes: one end sends and the other waits. On one loop the node would also hear its own printing. Being deaf while it prints spares it that.
- `eco` sends every character back. On a machine that prints its own typing, each character would print twice. Intel's manual tells its own users to set the Teletype to full duplex, which is the opposite of the telex habit.
- The message format is still **[open]**, apart from the end of her turn. +, +? and figure-shift D are marks a telex operator already knows. Whether the operator at a plant knows them is not known.
- The node has one input. One loop cannot be cut in one place and still work in another. Both points have since been ruled. See section 5.

Wording was offered here for section 9, brought up to the ruling on her turn. Flores took it into section 9 on 20 December 2026, with no more than two PROMs and a program that fits in 512 bytes. It now stands there and is not repeated here.

The price of +? was put too high when it was first offered. In the telegraph code the digits, + and ? are all in the figures case: + is figure-shift Z and ? is figure-shift B. She is already in figures when she types a figure, so the mark is two more keys and the node follows no shift to see it. A key is one code in both cases, so the node cannot tell 1 from Q. She sees that on her own paper. The price in bytes is two characters to match and one bit to remember the first: under thirty bytes by a rough count. Nothing is written.

#### What an erased 1702 reads

- Finding. Every bit of an erased 1702 is a 1, and its output is high. Programming writes 0s. Intel's data sheet for the 1601, 1701, 1602 and 1702, September 1971: "Initially, all 2048 bits of the ROM are in the "1" state (output high)."
- Finding. The MCS-4 calls a low level 1. On Intel's SIM4-01 a high level from the PROM reaches the 4004 as 0. Intel's programmer lists an erased 1702 as all P, and P is 0 to the processor. (MCS-4 Users Manual, February 1973, pages 56 and 88.)
- So an erased cell reads to the 4004 as 00, which is no operation. The harness fills unfilled cells with 00. The fill is right for a 1702 behind Intel's logic. It was chosen before this was looked up.
- Finding. The 1702A is the other way round. Erased, every bit is 0 and its output is low. (Intel data catalogue, 1976.)
- Finding, since. The 4008 and 4009 turn the sense over as well: behind them a high pin reads as 1. So an erased 1702A behind the pair reads as 00, and each part reads as FF behind the other's logic. The record for both parts and both kinds of logic is in section 3, and the harness fill now follows it.

### After week 1: the order check, the draw, and week 2

Written on 20 December 2026. The room's findings, and what is wrong with the three proposals in section 7.

#### The order check

- Verified. `outside/order inside/order-1.txt 1` reads Peter's list and changes nothing in it. A line must begin with the catalogue's name for a part. A line that starts with a quantity and cannot be read is refused.
- Verified. Order 1 in week 1: 19 lines pass and 15 are refused. It is 143 units.
- Refused for its week: the 2N3440. The only source on hand is Allied's catalogue for 1972, which counts from week 7. The part is older. A source dated before the campaign is owed.
- Refused for having no entry: the crystal, the two trimmers, the mica capacitor, the heat sink, the three sockets, the toggle switch, the ultraviolet lamp, and the four lots.
- Order 1 is closed and was not changed.

What is wrong with the rule:

- The technical seal names integrated circuits. It names no transistor, no diode and no passive part. A node cannot be built without them. The rule needs the seal to say what a catalogue part is below the level of a package.
- A resistor has no type number. An entry for one is a class, such as carbon resistors of a quarter watt. The rule does not say whether a class is an entry.
- A lot is not a part. Either a lot is opened into lines, or the rule lets a lot pass on the classes in it. The programmer's lot holds ten kinds of transistor, and none is in the record.
- The trip is not a part and the check passes over it.
- Nothing says which week an order belongs to: the week it is approved, or the week it closes. For order 1 both are week 1.
- The check reads Peter's hand. He wrote "16 pins" under a heading that says sockets. The check cannot know that. Either orders name every line in full, or the check learns his headings.
- The check proves that a part existed. It proves nothing about a price marked as an estimate.
- Every entry needs a dated document. Nineteen entries took most of the documents on hand. Order 1 would need about forty more.

#### Two regulators, asked for by Peter

- Finding, from the library. The LM309. National's advertisement in Electronics, 25 October 1971: "available off-the-shelf" in two cans, the LM309K at $6.50 for 100 to 999. Its first week on sale would be week 1.
- Finding, from the library. The 723. Dealers' advertisements in Radio-Electronics, November 1971, list a "723 voltage regulator" at $1.75 and at $1.19. Texas Instruments' catalogue of 1971 names Fairchild's uA723 in its cross-reference. Its first week on sale would be week 1. Allied's catalogue for 1972 has it at $3.13.
- Both were admitted by Christopher on 20 December 2026 and are in the record: the 723, and the LM309 in its two cans.
- What is wrong with the rule. Nothing is broken. Two things are not said. Peter has already drawn the supplies without a regulator and was charged nine hours. If one is admitted and he draws again, he is charged again. And the rule does not say whether it covers only integrated circuits or every part the seal does not name.

#### The draw

- Verified. `outside/draw` is built as proposed. It refuses a request that is not committed, one that is not pushed, one changed since its commit, a second draw on the same request however its path is spelled, a die whose sides do not each map to one face, and a number that is not whole. A die that hangs on another is not rolled unless that face came up.
- A roll is 1 + (SHA-256 of "commit:number:die", read as a whole number, modulo the die's sides).
- The request for the first suitcase is `outside/draws/0001-the-suitcase-order-1.toml`. It was pushed on its own. No draw has been made.

What is wrong with the rule:

- Christopher sees the request's commit before he gives his number. He could work out every face first. The draw is chance only if he does not. A die thrown on his desk for the number would settle it.
- The other way round, the room could shape a commit to suit a number it could guess. So the number must not be one the room can guess.
- A request has to be known by its file, not by its commit. Otherwise committing it again would buy a second roll. The tool goes by the file.
- One number has to serve many dice. The suitcase is one die and then 143. So a face cannot be read off the number by eye. It can be worked again by anyone.
- "Pushed" is asked of the remote at the moment of the draw. The tool cannot stop history being rewritten afterwards. The log keeps the commit's hash.
- The tool writes the log. It does not commit or push. "On its own, before Peter is told" is still the room's discipline.
- Nothing says how a wrong request is withdrawn. It would have to be before the number is given, and on Christopher's word.
- The line is drawn each plant each day, and the part each node each week. One request and one number for each is a great many numbers. One request a week, naming every die of that week, would do.
- Nothing says whether the bench node in phase 0 is a plant for the line draw.

#### The fare and the shops

Both by a search. The room did not read the pages.

- Finding. No fare between Santiago and San Francisco dated 1970 to 1972 was found. LAN-Chile's timetables of 1970 carry none.
- Finding, from a witness, and from a search result only. A travel guide of 1973 has a table of economy return fares with Santiago to San Francisco at $834 and to Miami at $598. The book is on loan only and the page was not read.
- So the trip stays booked at $1,250. The witness suggests that is high.
- Finding, from the library. La Nación in 1970 and 1971 has an importer of radio spares in Huérfanos, a customs auction of capacitors and resistors, and a maker of capacitors, coils and potentiometers in Arica. A semiconductor works was still an agreement in August 1971.
- Finding, from a witness for phase 0. The first transistors made in Chile are reported on 26 June 1972. So in November 1971 every transistor was imported.
- Not found: any advertisement that offers resistors, capacitors or transistors over a counter, or any integrated circuit on sale in Santiago.
- So nothing is added to what is found in Santiago. It stays at mains transformers.

#### The teleprinter on the bench

- Verified by reading the page, from the library. Siemens' description of December 1964, figure 49. In the two-wire single-current arrangement the receiving magnet and the send contact are in series between pins 1 and 4 of a four-pin plug. Pins 2 and 3 are bridged in the wall socket. The mains lead is separate.
- Finding, from the same description. The machine holds no source of line current. The one built-in supply it names is for the two-colour magnet. Siemens' instructions of March 1965 have a remote control unit standing beside the machine in a telex installation.
- Not found: what the ENTEL store's crates held, and still not the make of the machines in store.
- Correction. The stock is the Telégrafo's. The machines were bought for it. The line above stands as written. Ruled by Christopher on 27 December 2026.
- **[settled]** The teleprinter is a Siemens 100 with its cord and four-pin plug, a roll of paper, and the operating instructions the library holds. It has the narrow keyboard, with + on Z and ? on B. There is no remote control unit in the crate. Ruled by Christopher on 20 December 2026. The keyboard was first entered in section 12 as resting on no document. It now rests on the description of December 1964, and the entry is struck.
- What the room has told Peter he finds by looking. The plug has four pins. By the description, the send contact is between pins 1 and 2 and the magnet between pins 3 and 4. The wall socket that bridges 2 and 3 did not come, so he bridges them himself. Nothing in the crate makes line current. The description of December 1964, page 7, gives the narrow keyboard four rows and the motor about half a second to come up.
- The room has given him no reading of the meter on the plug. No document on hand gives the magnet's resistance.

#### Week 2 on Peter's desk

- Verified by reading the page, from the library. The MCS-4 data sheet of November 1971, page 4, figure 1. A CM-RAM line holds four chips: two 4002-1 and two 4002-2. Pin P0 picks between the two of a kind. Order 1 says "4002" and no kind.
- How the rehearsal's node numbers its four RAM chips has not been checked against that figure.
- Peter wrote the echo a second time, as `inside/node/eco-2.lst`, for 625 kHz and for one loop. It has run nowhere. By the ruling of 20 December 2026 it runs nowhere until Peter has built his node and burned the PROM. The rehearsal no longer runs the first writing either.
- The room read the programmer's circuit from a scan of the data sheet, pages 14 and 15. Every transistor and every value on Peter's sheet was read there. Not every wire was traced.
- How the rates were read in week 2. A byte of 00 written into an empty cell was charged as written: seventeen bytes, where the PROM itself needs fifteen burned. Hours were booked to the quarter, rounded up. Copying the maker's printed circuit was charged as drawing. The read and write switch and the write button were counted as one stage.

### After week 2: the room's node, the catalogue, and the page from La Nación

Written on 20 December 2026.

#### The room's node, from Peter's sheets

- Verified. `outside/wiring/banco.cpp` wires the pinned core as sheets 1 to 5 say. Nine checks pass. Every program in them is the room's own, made with a small assembler under `outside/checks/support/`. None prints a character or takes one in. Each holds the line at space for a counted time, and the room reads how long.
- Verified. The clock. Five bits by a program's count are five bits on the line. The same program on the rehearsal's node reads as four, because that node runs at 740 kHz.
- Verified. The sockets. With one PROM in the first socket, the processor is sent into the empty second socket. It walks through three empty sockets and past the last, comes round to 000, and has lost nothing.
- Verified. The loop. With no PROM at all, her printer prints what she types. The node hears its own sending on TEST. The node hears her key.
- Verified. The RAM. Four chips of the first kind answer as chips 0 and 1 on each of two lines. Four of the second kind answer as chips 2 and 3. A chip that is not there reads as 1111. A program written for the first kind finds no line on a node seated with the second.
- How the kinds are set. The seats are settings of the machine, written by the harness to the file MAME reads for them. Each seat is a 4002-1, a 4002-2 or empty.
- Finding. The pinned emulator runs ten minutes of line time in about three seconds here. A check that waits for silence meets the emulator's own end first. The harness takes either for silence.
- Not modelled, and taken as given: the clock drivers, the bus logic, the reset, the supplies, the half millisecond by which TEST trails the loop, and what a RAM chip holds at switch-on. In the room it wakes as all 0.
- Not as the rule asks. The checks were written before the wiring, but they were not run and seen to fail before the wiring was written. Two failed on the first run, and both faults were in the checks.
- The check that ran Peter's echo on the rehearsal's node is withdrawn. `outside/thirty` now runs thirty of the room's node with a program of the room's own. Nothing of Peter's has run on the room's node.

#### The catalogue and order 1

- Verified. The catalogue now holds classes: crystal, trimmer, mica capacitor, heat sink, toggle switch, ultraviolet lamp, socket, resistors, capacitors, perforated board and hook-up wire. Each rests on one document dated before the campaign. Six of the eleven lean, wholly or in part, on Intel's 1702 data sheet and the parts it lists for its own programmer.
- Verified by reading the page, from the library. The 2N3440 is in RCA's Transistor Manual, SC-12, copyright 1966, page 243. Its first week is now week 1.
- Verified. Order 1 in week 1: 29 lines pass and 5 are refused.
- Refused because the check cannot read Peter's hand: "16 pins", "24 pins" and "14 pins". They stand under a heading that says sockets, and the class is in the record.
- Refused because a lot must be of one class: "lot: board and wire", which is two classes, both in the record.
- Refused because it is no class at all: "lot: its parts", the programmer's lot. It holds ten kinds of transistor, a rectifier, three zeners, the 1N914 and nine lamps. Of the kinds not yet in the record, only the 2N3638 is in a document on hand dated before the campaign.
- These five go to Christopher before the suitcase is opened.

#### The page from La Nación

- Verified by reading the pages. La Nación, 2 June 1970, page 7, carries an advertisement: "REPUESTOS PARA RADIOS. FRANCISCO DOMENICHINI M. IMPORTADOR. ALONSO OVALLE 1128." It names no part.
- Verified by reading the page. La Nación, 6 July 1970, page 8, announces a customs auction at Los Cerrillos. Among the goods: "repuestos y piezas para radio y televisión: calibradores, condensadores, frecuencia intermedia, resistencia."
- What the pages bear. An importer of radio spares traded in Santiago in 1970, and capacitors and resistors for radios were in the country and reached the public. That resistors and capacitors could be had over his counter is an inference from what such a trade sells. No page says it.
- What they do not bear. Any one value, any stock on a given day, or any part a radio does not use. A disc of 0.01 uF is a radio part. A resistor of 5 watts and a capacitor of 4,700 uF are less sure.
- The search had the same importer at another address. The page read here says Alonso Ovalle 1128.

### After week 3: the first program is on paper

Written on 21 December 2026.

- Peter's paper of week 3 is `inside/node/program-1-answers.txt` and `inside/node/cifra.lst`. The listing is 232 bytes in one PROM, assembled by hand.
- Not done, by the ruling. The room has not assembled the listing, counted its bytes by machine, or run it. Whether it works is not known in the room or on the bench. It will be found on Peter's node, in campaign time.
- Finding. The page from La Nación bears the widening of what is found in Santiago, for small parts of the kinds a radio uses. It does not bear a given value or a power part. The ten disc capacitors are within it.
- Verified. The first run of `outside/thirty` on the room's node: thirty nodes up in 0.73 seconds, 32 keys answered by each in 0.42 seconds, 30 of 30 right. One run only.
- `outside/draws/0001-the-suitcase-order-1.toml` waits for Christopher's number: six throws of a die, in order. No draw has been made. Week 4 opens with it.

### Before week 4: admissions, the keyboard, and what the bench checks catch

Written on 21 December 2026.

#### Rulings

- **[settled]** The three socket lines of order 1 and "lot: board and wire" are admitted. Their classes are in the record, and a person can read what the check cannot. The form rule binds from order 2. Ruled by Christopher on 21 December 2026.
- **[settled]** "lot: its parts" is admitted on the maker's circuit, under the rule proposed in section 3. Verified by reading: Intel's data sheet for the 1702 is dated September 1971 on its cover, and prints the programmer's circuit and its parts list, every semiconductor in the lot by type. Peter's sheet copies it from pages 13 to 17. September 1971 is before week 1.
- So no line of order 1 is refused any longer. The five admissions are in `outside/catalogue/admitted.toml`, which `outside/order` reads. It prints each of the five as admitted by ruling and refuses none. An admission is for one line of one order. The request for the suitcase stands as it was pushed.
- **[settled]** All five 4002s are the first kind, the 4002-1. Christopher's word, on 21 December 2026. Peter is told when the suitcase opens.
- **[settled]** One wall socket for the four-pin plug comes from the ENTEL store, and ten disc capacitors from the importer, both on the bench on the Monday of week 4. The capacitors are what the importer had, not a value Peter chose. Ruled by Flores on the same day.
- Correction. The stock is the Telégrafo's. The machines were bought for it. The line above stands as written. Ruled by Christopher on 27 December 2026.

#### The keyboard

- The room told Peter the narrow keyboard has three rows. That was wrong, and more than the count was wrong.
- Verified by reading the page, from the library. Siemens' description of December 1964, page 7, figure 7, shows the narrow keyboard: four rows. The top row is the ten figures on keys of their own. Z carries + and B carries ?. The two shift keys stand at the ends of the bottom row of letters. The figure is of the German key assignment.
- So + on Z and ? on B stands, and now rests on a figure. Which keyboard the stored machines in Chile had still rests on no document.
- Verified, from the library. The same description, at figure 15, and the operating instructions of March 1965, section 2.1: after the letter shift, the keys that carry only figures or signs are locked. After the figure shift, the keys that carry only a letter are locked.
- So the figures cannot be struck in letters. Peter's page of week 3 has her typing QWER for 1234. On this keyboard that cannot happen. He has corrected it in `inside/node/program-1-answers-2.txt`.
- Verified, from the library. The machine prints small letters. Her paper reads produccion.
- **[settled]** The bench machine's keyboard is as figure 7 shows: its own row of figures, the case lock, + on Z and ? on B, and small letters. It rests on the description of 1964. Ruled by Christopher on 21 December 2026.
- **[settled]** Peter's answer of week 3 was wrong through the room's error and costs him nothing. Ruled by Christopher on the same day.

#### What each bench check catches

- `outside/faults` spoils one thing in a copy of the wiring for each of the nine bench checks, builds the emulator from the copy, and runs the checks. The wiring itself is never touched.
- Finding. On the first run eight faults were caught and one was missed. With every empty socket reading FF, the check of the sockets still passed. The pinned core passes over FF as it passes over 00. The data sheet gives FF no meaning. The check had proved that the walk comes round, and nothing about what an empty socket reads.
- The check now reads a cell of the empty second socket and says whether it is 00. It is caught by the same fault. All nine faults are caught.
- Finding. The new check leans on a FIN in the last cell of a page taking its byte from the next page. The pinned core does this.
- Verified by reading the pages, from the library. The MCS-4 data sheet of November 1971, pages 5 and 6, says of FIN only that the contents of register pair 0 are sent out as an address at A1 and A2 time. It says nothing of the last cell of a page, and nothing of which ROM answers. It gives the codes FE and FF no meaning. So the check rests on the core and not on a period document. `outside/faults` kept, by Christopher's word.

| Check | The fault it catches |
|---|---|
| Five bits by the program's count are five bits on the line | The clock is the rehearsal's 740 kHz |
| The rehearsal's node runs the same count faster | The rehearsal's node is given 625 kHz |
| An empty socket reads as 00 and the walk comes round | An empty socket reads FF: the pull-downs of sheet 2 left off |
| With no PROM her printer prints what she types | Her printer is on the node's key alone |
| The node hears its own sending | TEST follows her keyboard alone |
| The node hears her and she sees her own key | TEST follows the node's key alone |
| Four chips of the first kind are chips 0 and 1 | P0 is not wired: both chips on a line take one number |
| Four chips of the second kind are chips 2 and 3 | The kind of chip is ignored |
| A program for the first kind finds no line on the second | The key answers as chip 0 whatever sits in U17 |

- Verified. Each check failed with its fault in and passed with it out. The tool says which checks failed. It does not say how.
- Two of the faults break more than the check they were aimed at. The wrong clock fails six checks, because every check counts time. P0 left unwired fails six, because the second chip's unused port then stands over the key.

#### The draw

- Not done. No number was given for request 0001. The first message held a placeholder where the six throws should be, and the second held six blanks. The room has drawn nothing. Week 4 has not opened.

### Week 4: the first draw, and the node on the bench

Written on 21 December 2026.

- Verified. The first campaign draw was made on Christopher's six throws, 655244, on the request pushed in week 2. The suitcase die came up 5 of 6: whole. No unit was rolled. The log was committed and pushed on its own before Peter was told.
- So all 139 pieces and four lots are on the bench, and order 1 is paid: $2,658.03.
- Peter's week 4: two and a quarter hours of writing, the node built in twenty-four and a half, and thirteen and a quarter on the programmer. Forty hours.
- Verified. With the node built and no PROM in it, the room typed all 32 keys at its own node, seated with four 4002-1 and no PROM. Each was printed as struck. That is what Peter was told his teleprinter prints.
- The rails and the clock have no model. The room told Peter they look as his sheets say.
- The room's reading of the rates. Building is "wired and checked". The room has taken the meter on the rails, the oscilloscope on the clock and the trial of the loop with no PROM as that checking, and charged nothing more for them. No rate is settled for a trial of a program, or for finding a fault. Week 5 needs one.
- Nothing of Peter's has run. His node and his programmer must both be built, and a PROM burned, before the room runs a listing of his. The programmer wants two and three quarter hours more.
- `outside/draws/0002-week-5.toml` is pushed and waits for a number. It names the part, for one node of twenty packages. What it leaves to Christopher: whether a PROM seated in the week is a package for that week, and whether the bench node is a plant for the line draw.

### Week 5: the trials, the break, the hand switch and the calendar

Written on 21 December 2026.

The draw.

- Verified. Request 0002 was drawn on Christopher's six throws, 141164. The part die came up 77 of 100: no part dies. The log was committed and pushed on its own before Peter was told anything of week 5.

The telex clearing signal. Asked by Flores.

- Verified, on the library shelf. C.C.I.T.T. White Book, Volume VII, fourth plenary assembly, Mar del Plata 1968, published at Geneva in 1969. Recommendation U.1, paragraph 8, page 4 of the Recommendation: the supervisory equipment "shall be arranged to interpret a signal of 'start' polarity as a clearing signal within 300 and 1000 milliseconds". Paragraph 1 makes the free line a permanent signal of start polarity. The room read the page as an image, from the scan in the ITU's history library.
- The clear-confirmation signal must come back within 350 to 1,500 milliseconds. Same page.
- Finding. The ITU's own link for Volume VII opens Volume VIII. Volume VII is the file numbered one before it.
- Peter's mend B calls a break after 330 to 460 milliseconds of no current, by his own count. That is inside the figure.

The room's tools.

- `outside/trial` is new. It burns a listing, seats it in the room's node, strikes keys one at a time and prints what her printer printed. It takes no trace.
- Her keyboard's lock is in the harness, from figure 7 of the 1964 description. A figure key is refused in letters. A key that carries only a letter is refused in figures.
- Finding. The room takes her keyboard's case to be her printer's case. For her own shift keys it cannot be otherwise: on one loop her shift reaches her printer only through the loop. For a shift the node sends it rests on the same mechanism. The room has not read that in a document. Read on 22 December 2026, and wrong for a shift the node sends. See week 6.
- The record of figures in the harness holds the ten figures, + and ?. Any other figure is shown as unknown. No Spanish type chart has been found.
- Finding. The room's node runs through ten minutes on the line in 2.85 seconds: about two hundred times the bench. A trial waits a tenth of a second of the room's clock for a quiet printer. That is many seconds on the line.
- Finding. The checks' backstop of ten minutes on the line is too short for a trial typed key by key. A trial may run an hour. A stopped emulator is not read as a quiet printer.
- The hand switch S2 of sheet 3 is now in the room's node. Moved to the line terminals, it opens the loop, because nothing is on them. A tenth bench check proves it, and `outside/faults` catches a tenth fault.
- The switch is moved by the pinned MAME's own scripting, from a file the harness writes. MAME is not edited. Verified: the build's check of the pinned tree still passes.
- Finding. When the loop opens, the room's printer reads one character of five spaces and then nothing. A real machine runs open. The harness has no model of that. The entry for the far teleprinter in section 12 covers it.
- Finding. When she types while the node sends, the loop is at mark only where both are. Her printer prints the mixture. That is the one loop as drawn, not a quirk.

The trials. Peter's are in `inside/node/trials-week-5.txt`.

- Ruling 18 is met. Peter's node was built in week 4. His programmer was finished and the echo burned on the Monday of week 5. Only then did the room run a listing of his.
- Verified. Six trials, all on the room's node as Peter drew it, with four 4002-1.
  1. The echo, `eco-2.lst`. Every key came twice. The first of Peter's programs to run.
  2. The first program, `cifra-2.lst`. At switch-on it gave the turn. 1234 and +? were answered with produccion 1234.
  3. The same. Asking, zb in letters, a second figure, a line end inside a turn, a space inside a figure, and eighteen figures. All as written. Fourteen characters are kept.
  4. The same, with the hand switch. The figure held outlived an open loop. A figure left open was taken by the next +?, break or no break: what mend B is for.
  5. The third writing, `cifra-3.lst`, in two PROMs. A figure left open and then a break: the figure held stayed. With no break, the next +? ended the open turn.
  6. The same. A node that holds nothing answers with the bare word. Keys struck while it printed spoiled the line on the page and did not change the figure held.
- No trial failed. No pin was looked at. The oscilloscope rule has not been used.
- The first attempt at trial 1 died in the room's own tool, when the emulator ran out its ten minutes. No character had been read. Nothing was seen, and nothing was charged.
- Finding. Every line of the section 9 scenario has now run on the room's node. Whether that is the first program passing section 9 is Flores's to say, with Emilia.
- Not run: a break shorter than 300 milliseconds, mains off and on with a figure held, and anything on a line. The second emulator has run nothing of Peter's.
- The room counted by machine the bytes that differ between the second writing and the third: 54. It read the two byte columns and nothing else. It did this to charge the writing, before the third writing was burned. Christopher is asked whether that is inside ruling 18.
- Charged to Peter in week 5: 14 hours and 3 minutes. He waits from the Wednesday.
- The second card was written here from Emilia's five changes, because the cast has no other hand. Christopher may replace it.

What is wrong with the trial rule.

- A trial has no length. Trial 3 was some seventy keys and thirteen answers and cost what trial 2 did. A machine left running all day would cost a quarter of an hour. The room suggests a quarter of an hour for each quarter of an hour at the machine.
- The room charged nothing more for moving the hand switch in a trial, or for changing the PROMs between trials. The rule does not say.
- Finding a fault at the desk is free, and so is thinking. So the cheapest way to mend is always to think, and a pin is never worth its quarter of an hour unless the page cannot tell two faults apart. No trial has failed yet, so this has not been tested.
- The room has no tool that shows a pin. It will need one the first time Peter pays for one.
- A trial lost to the room's own tool is not a trial. The room has charged none.

What is wrong with the rule that the room takes no trace.

- Nothing in the rule itself. It was kept: the room saw the six pages and nothing else.
- The room's trial names the shifts and the line keys her printer takes. Her page shows none of them. Peter knows a shift at the bench only by her keyboard's lock or by the next character. His bench book says so.
- The second emulator must run Peter's work before the gate. The same rule should bind it.
- The byte count above is the one place the room read Peter's listing without running it.

What is wrong with the feasts.

- The first kind takes nothing before the gate. The library shows Christmas Day and New Year's Day, and both are Saturdays. Holy Week is after the gate. On a bench of five days of eight hours, no calendar feast closes a day in phase 0, unless the days round them are named. The paper shows no half day on 24 or 31 December.
- The rule has not said that the bench has five days of eight hours. It follows from the closed day of eight.
- No notice of the legal holidays was found in the paper. A dated list is a lookup owed.
- The marking has no threshold. Read as written, every week from 6 to 19 is marked: the paper has a dated political event in each. The room has marked by a narrower reading: people in the street or work stopped in Santiago on a working day. That marks weeks 6, 7, 8, 10, 18 and 19. Christopher is asked which he means. Week 6 is marked on either.
- The rule does not say which days close. It matters to a burn or a trial in mid-week. The room suggests the days from the event's own day, and for an ordinary week the first days of the week.
- Several events were only reported after the day. Peter cannot plan round those. That is as the rule intends.
- Planning buys Peter little. Unused hours are not carried to the next week. He can only choose what to do first.
- A closed day costs nothing in a week where Peter waits. In week 5 he left twenty-six hours unspent. The feasts press only when the hours are wanted, and the scenario has already run with fourteen weeks to the gate.
- The milestone feast needs someone to say the milestone is passed. The trials ran in week 5. Acceptance is Emilia's and the word is Flores's. The feast should follow the word, not the trial.
- Weeks 1 to 5 were worked through a feast and an emergency. 8 December was a Wednesday in week 4. Santiago province was an emergency zone from 2 to 9 December. The departure is entered in section 12.
- The room read the paper as text taken from the scans by machine. It did not open the page images, and it did not read every line. "Announced" means the earliest notice found.

The request for week 6.

- `outside/draws/0003-week-6.toml` is pushed and waits for a number. It names the part, for twenty-two packages: two PROMs are seated now. It names the street, for a marked week, and the die for more. It names no milestone feast: Flores has not said the first program passes.

### Week 6: the second emulator, the trial's telling, her seat and the fourth writing

Written on 21 December 2026.

The draw.

- Verified. Request 0003 was drawn on Christopher's six throws, 546654. The part die came up 75 of 100: no part dies. The street die came up 2 of 4: the street stays open. The die for more was not rolled. The log was committed and pushed on its own before Peter was told anything of week 6.

Spike 4: the second emulator.

- Verified. inside4004 is pinned at commit `43c1a077c7fec2c7a3ff21e874f943ec41e00e61`, of 21 December 2021, in `outside/emulators/inside4004.pin`. `outside/emulators/build` fetches it, checks the commit and checks that no file of it has been edited. It is ignored by git and never committed. Its licence is CC BY-NC-SA 4.0.
- The wiring round it is the room's, in `outside/harness/second.py`. It is sheet 3's loop and sheet 5's RAM: four 4002-1s on two command lines, the node's key on bit 0 of the first RAM chip's port, and TEST at 1 while the loop is at space.
- The teleprinter round it is the room's own, counted in machine cycles. It is not MAME's null modem. So the two emulators share no processor, no RAM and no teleprinter. They share the room's reading of the sheets.
- Measured. It runs about 48,000 machine cycles a second here: a second and a half for each second on the line. pypy3 is not installed.
- Verified. Four checks with programs of the room's own. Five bits by the program's count are five bits on its line. It answers her keys as the first does. Its hand switch opens the loop and closes it. Its RAM keeps a character and gives it back.
- Finding, a quirk of the second emulator. Its 4001 takes a byte E2 for the instruction WRR wherever it stands, the second byte of a two-byte instruction included. If that ROM chip was the one named by the last SRC, it then reads a bus that nothing drives, and stops with a Python error. Shown with a program of the room's own: `FIM P1,$E2` after `SRC P0` stops it, and `FIM P1,$E3` does not.
- Finding. Peter's first program stopped the second emulator at switch-on for that reason, in the second writing and in the third. The echo did not.
- So the room does not use its 4001. The node has none: its store is four PROMs behind TTL, on sheet 2. The room's store latches the address in three steps and gives the byte in two, on the emulator's own clock. The 4004 and the 4002s are the emulator's, unedited. The quirk is recorded and not leaned on.
- Not checked: whether a real 4001 would do the same. The timing pages of the MCS-4 manual are the place to look. It is a lookup owed.
- Verified. Every PROM Peter has burned has run on both emulators, with the same keys: the eight trials of his bench books.

| Trial | PROMs | Keys and moves | Characters printed | The two |
|---|---|---|---|---|
| 1 | The echo | 16 | 32 | agree |
| 2 | The second writing | 7 | 38 | agree |
| 3 | The second writing | 66 | 330 | agree |
| 4 | The second writing, with the hand switch | 26 | 126 | agree |
| 5 | The third writing, with the hand switch | 40 | 237 | agree |
| 6 | The third writing, five keys struck with no wait | 24 | not counted | disagree at one step |
| 7 | The fourth writing, with the hand switch | 47 | 235 | agree |
| 8 | The fourth writing, seven keys struck with no wait | 38 | not counted | disagree at two steps |

- Finding. Trial 6 disagrees at one step of twenty-five: the step where five keys are struck over the node's own line. The first emulator printed 25 characters there and the second 26. Three in the middle differ. Before that step and after it the two agree, and the figure held is 12 on both.
- Finding. Trial 8 disagrees at two steps of thirty-nine, and they are the two where figures are struck over the node's line. After the line keys and asking, both emulators answer `produccion 12`.
- Finding. A program of the room's own does the same. It sends four characters after each key. With one key struck over them the two emulators agree. With three, the first prints five characters and the second four.
- So the disagreement is where two senders are in the loop at once. It is not shown to be in the processors. The room takes it to be in the two teleprinters: when a hurried key begins, and how the printer finds its place again in a spoiled line. Which of the two, it has not shown.
- Finding. Neither teleprinter is her Siemens. What her page shows when she types over the node is proven by neither emulator. Both show that the paper is spoiled and that the figure held is kept.
- Verified. The first emulator gave the same page three times running for the hurried keys of trial 6.
- Not run on the second emulator: the Busicom program, thirty nodes together, and anything on a line.

A lapse. Recorded on Christopher's ruling of 22 December 2026.

- The output of trials 1 to 6 named shifts her page does not show. Peter was told of a shift he could not have seen at the bench. Nothing is recharged or rerun. The tool was changed before trial 7.

What the trial tells. Ruled by Christopher.

- Verified. `outside/trial` now prints, after each key, the lines of her page that changed, and which keys are locked when that changes. It names no shift. Three checks.
- Finding. A shift, a line key and a character that prints nothing all read "nothing on the page". So does a node that did not answer. From her seat the lock is the only sign that a shift came.

A look at a pin. Ruled by Christopher on 22 December 2026.

- Verified. `outside/pin` makes a trial with the oscilloscope on one pin. It prints the trial as `outside/trial` does, and then each level at the pin and how long it held. Nine checks, each seen to fail before the code was written.
- The pins the room models are six points of the wiring in `outside/wiring/banco.cpp`. TEST, pin 10 of the 4004: 1 while the loop is at space. The loop at the terminals: 1 while current flows. U17 O0, the node's key: 1 opens it. U17 O1, O2 and O3, which sheet 5 takes to posts.
- Verified. With a program of the room's own, five bits by the program's count hold TEST at 1 for 99.5 milliseconds, and the loop at 0 for the same time. A key of hers shows at TEST and does not show at the key.
- A pin that is not one of the six is refused before anything runs.
- Not modelled, so not to be looked at: the two clock phases, SYNC, the four data lines, CM-ROM, the four CM-RAM lines, reset, the supplies, every pin of the PROMs and of the bus logic, and the ports of U18 to U20. The pinned core has outputs for SYNC and the CM lines. The room's wiring does not connect them. Connecting them is more wiring, not an edit to the core.
- Finding. A look shows levels and times. It shows no volts, no edge and no ringing. Peter at a real oscilloscope would see all three. The board is not modelled electrically, by rule.
- Finding. A level that held a second or more is not timed. The room waits for a quiet printer between her keys, and the node's clock runs on meanwhile. The time between two keys is the room's and not hers.
- One pin is looked at in one run. A second pin in the same trial is the same trial run again by the room, charged as a pin and not as a trial. That leans on the first emulator giving the same trial twice. It has, each time it was tried.
- The probes are written to MAME's own log by the wiring, and there is a log only when a pin is asked for. A trial with no pin named reads nothing but her printer. The core is not edited.
- `outside/faults` still catches its ten faults with the probes in the wiring. No fault is aimed at a probe.
- Not built: a look at a pin of the second emulator. It has every pin as a wire.

Her seat, and Emilia at the machine.

- `outside/seat` is the room's reading of "her keyboard through `outside/trial`". `outside/trial` takes the listing's path and all the keys at once. A sitter who chooses her next key from the page needs many visits, and must not be handed the path. The seat keeps the burned PROMs and the keys struck, and plays the whole sitting again from switch-on at each visit, through the same code as a trial. It is Christopher's to accept or refuse.
- Verified. Eight checks. A visit tells only its own keys and shows the whole page. A locked key will not go down. The hand switch is refused: it is on the node's box. If the sitting played again prints otherwise than she was shown, the room stops and says so.
- A lapse of the room's. The first sitting was lost. The room kept her seat in a temporary folder, and the session ended while she sat. Nothing of it is reported or charged. The seat is now kept under `outside/.seat/`, which is ignored by git.
- Verified. The second sitting: 54 visits, 270 keys, 1,134 characters on the line, 170 seconds of line time, one switching off and on. The room played the first half again from her own list of keys and got her page, line for line. The second half is the page the seat holds.
- Her word: yes, with five conditions. It is in `inside/node/emilia-sat.txt` with her page whole.
- Finding. `outside/seat on` throws the page away. Paper is not thrown away by a switch. Her page before it was kept only in her own report, and checked by playing it again.
- Finding, and mended. A shift key struck with no wait did not move her lock in the room's tool: the next figure key was refused. Her own shift key moves her lock as it goes down. One check, seen to fail first. She met it at her visits 49 to 51 and asked about it. It was the room and not the machine.
- Finding. The room has no clock for her. The agent took ten minutes. A worker reading a card would not. The room charged a quarter of an hour to seat and three quarters at the machine, from 54 visits at half a minute, 270 keys at a second and 170 seconds of printing. It is an estimate and Christopher's to correct.

What is wrong with Emilia played by a fresh agent.

- She was not given "nothing else". The harness that starts an agent attaches this repository's CLAUDE.md, Christopher's own working rules, a list of changed files with their names, and the latest note from Christopher. The room cannot withhold them. She said so herself when asked, and said she opened no file.
- So she knew before she sat that the machine is emulated, that the node has 1,024 bytes, and what Emilia's acceptance rules are. She says she would discount her yes by that much.
- She did not know the listing, the sheets, Peter's reports or this document. Her conditions are about the card and the page, and each can be checked against her page.
- A fresh agent is the same model as the room and as Peter. It is a fresh memory, not another head. It reads a letters case and a figures case faster than a worker would, and said so.
- Tiredness is played, not suffered. She slips on purpose. She hears no printer, so "while the machine writes" is a word in a command.
- The keyboard reaches her as the room's description of it. The room named "two keys for a new line". A worker has only the key tops, and the room has no record of what is engraved on them.
- The room's record of her keyboard has ten figures, + and ?. Any other sign shows as a smudge.
- Her choices cannot be replayed. Her keys can, and were.
- Flores ruled that acceptance is Emilia's. By this rule an agent's word stands as hers. Flores gives his own word after it, and he is the arbiter.

The fourth writing.

- Counted by the room, to charge it: 298 bytes, eight of them different from the third writing, 52 in the second PROM.
- Verified. It ran at its first trial, in week 6, after it was burned. A line end drops the figure before it: `5`, the line keys and `+?` leave `produccion 1234` standing, where the third writing took the 5. The rest of trial 7 is as the third writing did it.

### Week 6, after Emilia sat: the teleprinter, her lock, the 4001, the survey for spike 2 and the rulings of 22 December

The draw.

- Request 0003, for week 6, gave: the part, 75 of 100, and no chip dies. The street, 2 of 4, and it stays open. Which and more were not rolled. Christopher asked on 22 December 2026 that each report say what that week's draw gave.

The teleprinter. Christopher suspected the room's machine of being kinder than a Siemens, and asked what it does with a key struck while the node is sending.

- Verified, by reading the pinned source. The first emulator's teleprinter is MAME's null modem, `src/devices/bus/rs232/null_modem.cpp`, unmodified. It is a serial port, not a mechanism. A key from the harness goes into a buffer and is sent as soon as its own sender is free. It does not wait for the node. Its sending and its receiving do not know of each other.
- Verified. The wiring puts her keyboard's contact and the node's key in one loop, so two senders at once spoil each other. A program of the room's own held the loop at space for five bits, twelve bits after a key began. Three keys, a b c, were struck with no wait. Her printer got the a whole and three spoiled characters after it. `outside/pin` showed her keys and the node's space in the loop together.
- Verified. Keys struck with no wait leave her machine one after another, 150 ms each. That is 400 a minute. The operating instructions of March 1965, section 4, give the same: 400 strokes a minute, and a faster stroke is stopped by a keyboard lock. The description of December 1964, section 5.11, says no other key can be struck while a character is being sent. The room's buffer and the Siemens's lock come to the same from her seat, for a typist who strikes as fast as the machine allows.
- What the Siemens documents say of a machine on a loop, read by the room on the page images. Both are on the library shelf. What is sent is written by the machine's own receiver (description, section 3). To interrupt an incoming transmission the operator strikes a key repeatedly (operating instructions, section 5). She is told not to strike a key while an answer-back runs (section 3.4). No lock on the keyboard during reception is described in either. The lookup also read the two-wire circuit of figure 49 and section 8.733, where writing against a sender spoils a character. The room has not read those two pages itself.
- So for a key struck while the node sends, the room's machine and the Siemens agree. Neither holds the key. Both put it on top of the node's character. Nothing was changed here.
- Finding. The node is deaf while it prints because Peter's program does not listen then. That is the program and not the teleprinter.
- Finding. The two places on her page were not figures taken from keys that spoiled the paper. At `####?` she struck the carriage return alone after 77. The carriage went back and `460+?` was printed over `+?77`. The node was not sending. At `########89# 300` she had struck `300+?` whole before the node began. Her next four keys, struck with no wait, fell on the node's answer and on its line feed, so the answer was printed over the line before. The replay below prints the same two lines.
- Finding. Where the two emulators disagree, at keys struck over the node's line, the room still puts it down to the two receivers. The first's is MAME's serial receiver. The second's is the room's own sampler. Neither is a mechanism. The register of departures already has the far teleprinter as a perfect receiver. The description does not say what a T100 prints for a spoiled character.

Her lock. This is where the room's machine was kinder.

- Verified, from the description of December 1964, section 5.11, read on the page. Striking A... or 1... moves the locking rail. The rail locks the keys that carry only figures or the keys that carry letters. The description names nothing else that moves it. The printer's case is another mechanism (section 5.491, as the lookup read it). No coupling between the two is described. The operating instructions, section 4, warn that a distant machine may be set for figures when letters are sent to it.
- Finding. So a shift from the node moves her printer and not her keys. It is an inference from what the description leaves out, not a sentence in it. The service manual, Ba T App 100, was not found. A Dutch army manual of 1972 names only the keys too. It is a witness.
- The room had taken her keyboard's case to be her printer's case, and said in week 5 that it had not read that in a document. It was wrong for a shift the node sends. After the node's `+?` her printer is in letters. The room locked her figure keys there. A Siemens does not.
- Mended, failing check first. Two checks: a shift from the node moves her printer and not her lock, and the room's telling does not report it as a lock. Both were seen to fail. Her lock now follows her own two shift keys, in the trials of both emulators and at her seat. `outside/spike0` runs 107 checks and passes. `outside/faults` was not run again: the wiring was not touched.
- Verified. Emilia's keys played again on the mended tool: her 51 commands that strike keys and the switching off and on. At every asking that both pages have, the node answered the same. It held 395 at the end. Five places on her page differ:
  - `400` struck without the 1... key printed `rpp` before her `zb`. The room had refused the 4.
  - `hola`, twice: only the `h` went down, because her keyboard was still in figures from her own 1... key. The room had let all four down. The second time the rest of her command, an asking, was not struck.
  - `05+?` struck after the node's answer without the 1... key printed `ptzb`. The room had refused the 0.
  - `390+?` struck without the 1... key printed `eopzb` and got no answer. The room had refused the 3.
- Finding. Her finding that a figure key struck without the 1... key does not go down is true only at a keyboard left in letters. After her first 1... the figure keys stay free. A turn typed without the 1... key then prints letters, ends in `zb` and gets no answer. The node keeps none of it.
- Finding. The replay plays her keys and not her. She chose each key from the page she had. Her word was given on the kinder machine. She sits again in any case.
- Peter's papers say the figure keys lock when the node has printed its `+?`: trial 8, and her sitting as he reported it. That came from the room's tool. He has put it right on his own paper, as a thing he had wrong, in trial 9 and in the check of the fourth card. The earlier papers are not edited. Whether it should stand so is Christopher's to say.

Her seat and its rate.

- The rate is in section 7. Verified: two checks, seen to fail first. `outside/seat --count` gives the turns and the quarters of an hour charged.
- By the rate her sitting of Tuesday is a quarter of an hour, 54 turns at half a minute, 270 keys at a second and 170 seconds of printing. That is 49 minutes and a little: an hour. It stands as Peter charged it.
- Finding. The seat's count starts again when she switches off and on, because the seat throws the sitting away there. A sitting with a switching off is added up by hand.

The 4001 and the command line. A lookup owed since spike 4, on Christopher's lead.

- Verified, on the page. The MCS-4 data sheet of November 1971, page 9, note 2: "The CM-ROM and the selected CM-RAMi lines are always activated during A3 time. They are also activated during M2 time if an I/O and RAM instruction was fetched by the CPU, and during X2 time if an SRC instruction was fetched by the CPU." It is on the library shelf.
- The Users Manual of February 1973 says the rest in words, as the lookup read it on pages 15 and 18: a selected ROM takes the second half of an I/O instruction from the bus at M2, when the command line is true. The room has not read those pages itself. The manual is later than the phase 0 seal.
- Finding. So a 4001 does not look for an instruction on the bus by its pattern. It waits for the command line at M2. The second byte of FIM, JUN, JMS, JCN or ISZ is not an instruction fetched, and the processor raises no command line for it. A byte E2 there writes no port. No document found says that last step in words. It is an inference.
- Verified, in the pinned core. MAME's `mcs40.cpp` sets its I/O flag only from the first byte of an instruction, and raises the command line at M2 only when the flag is set.
- Witnesses the lookup names and the room has not read: a redrawing of 2006 of Intel's own 4004 schematic, and a reading of 2009 of the 4001's transistors. Both agree.
- Finding. The second emulator's 4001 is wrong where it takes E2 for WRR in a second byte. The room's own store stands in its place, as since spike 4.
- Not found: an MCS-4 Users Manual dated 1972 or earlier.

Spike 2, the survey. Christopher allowed it to begin on 22 December 2026 as the room's rehearsal. Nothing is pinned. Nothing from it reaches Peter. A lookup made the survey, and the room checked the commits, the licence words and the hashes below against the files it left.

| Core | Licence | The machine it is | What it did here |
|---|---|---|---|
| Open SIMH, `github.com/open-simh/simh`, at 87eb7d5e96f9ce0ee6ac183e20160e5c486b0712 | `LICENSE.txt`: "to deal in the Software without restriction" | A PDP-8/E, 4K to 32K, with no timing of its own | Built in 14 seconds. Passed the seven MAINDEC-8E tests it carries. Ran FOCAL, 1969. |
| `github.com/simh/simh`, at 45ccc78448bc4195609c96311d74da34876caa9d | The same words, and then terms of its own for later changes: unmodified use of the master branch is licensed | The same PDP-8 code, less than fifty lines apart | Not built. Its makefile stops to ask whether to install packages. |
| Douglas Jones's PDP-8/E emulator, `homepage.divms.uiowa.edu/~jones/pdp8/pdp8e.txt`, sha256 3bfcfdb4cce10f8f83f80efd87515546b301f34cb2cd4eb35c1215aa1d9db006 | README: "There are no restrictions on reuse or further distribution of this code for any purpose whatsoever." | A PDP-8/E, with its cycles counted | Built unmodified, with flags. Ran FOCAL, 1969, and five of the MAINDECs. |
| `sictransit/core8`, at 640cc4b052ce81490033d9941fc82d7fad88b844 | GPL 3 | A PDP-8/E | Not built. It needs a .NET toolchain. |
| MAME's own `pdp8.cpp`, at the pin | BSD 3-clause | Nothing yet. Its header calls it a skeleton | Not usable. |

- Verified by the lookup, not repeated by the room: both SIMH and Jones ran DEC's tape DEC-08-AJAE-PB, "FOCAL, 1969", with no screen and printed the same opening dialogue, 4.0000 for 2+2 and 0.8415 for FSIN(1). The tape is 7,790 bytes, sha256 38f837ba089a57cf24f3f71f5218b900d781a3126ee3f1923398b84670c859e6, from `pdp8online.com`. A second copy elsewhere decodes to the same words.
- Finding. The tape carries no licence. One later project says DEC released its PDP-8 software to the public. The room has not read that statement.
- Finding. Every usable core is a PDP-8/E. None models an 8/S, its serial adder or its times. SIMH can be slowed to a flat rate, which is not a model. Whichever model Santiago copies, the emulator will be an 8/E standing in for it. Section 12 already says stock SIMH stands for Santiago's copy.
- Finding. The two SIMH trees are one core. The independent pair is a SIMH and Jones. Jones's is not in git: it is one file, replaced in place when he changes it, on a site its own page says will be frozen in April 2027. A pin by hash will break. His licence allows a copy to be kept. Whether the repository keeps one is Christopher's.
- Finding. Replay is not established for either. SIMH's keyboard asks the host's clock, and Jones's polls its input. When a key arrives against the count of instructions depends on the host. SIMH can be told to send a key after a count of instructions, and that worked.
- Finding. SIMH's teletype took no keys from a pipe. It took them from a socket.
- Not looked at: how a 110-baud teletype port meets a 50-baud line, the words FOCAL leaves free, and whether it has a random function. Those are spike 2 itself.
- Other cores were read and set aside: three in hardware description languages that need tools not on this machine, two of them without a licence; a patched SIMH for a lamp panel; several with no licence at all.

The second round of 22 December.

- **[settled]** Peter's earlier papers stand as written, with his correction after them. Nothing already committed is amended. Trial 9's half hour is charged in full. Ruled by Christopher on 22 December 2026.
- Christopher closed his question on the teleprinter. A held key was not the fault. The lock was.
- The turn in figures was Flores's proposal. Peter refused it, with reasons, on Flores's own instruction to stop at a fault. His page stands: `inside/node/program-1-turn-in-figures.txt`. Flores withdrew the proposal on 27 December 2026. Recorded on Christopher's word of the same day.
- **[settled]** If Flores's word is given in week 6, the milestone feast is taken at the start of week 7, and its die goes in that week's request. When week 6 closes the room pushes the request for week 7 and asks for the number. It does not open week 7. Ruled by Christopher on 27 December 2026.
- Peter stopped at Flores's second item, on Flores's own instruction to stop at a fault. The room has run nothing and counted nothing for it.
- **[settled]** Quintana's answer is drafted by the room, outside the seal, before week 9, from what the library and the witnesses say of Havana's machine. Each line is marked as found, with its source, or as invented. Christopher settles it line by line, and only then does it go under `inside/`. Nothing of the draft reaches Peter first. Ruled by Christopher on the same day. Not begun.
- **[settled]** The dated scans of the handbooks go on the library shelf with their dates. Peter may read them from week 9 and not before. Until then his paper on the family stays marked as from memory. Ruled by Christopher on the same day. Not begun.
- **[settled]** Spike 2 pins Open SIMH by commit, as MAME is pinned. Before the pin a run must replay exactly, with no host clock and no live input. The build refuses the features of an 8/E that an 8/S did not have, taken from the maker's books. That the room's sector machine is a parallel core standing for a serial one is to be registered as a departure, with how its speed is held to a serial machine's. Ruled by Christopher on the same day. Not begun: nothing is pinned.
- Verified. The licence words on Douglas Jones's emulator, read in his own README: "This is freeware, of uncertain function and uncertain utility. There are no restrictions on reuse or further distribution of this code for any purpose whatsoever." They plainly allow a copy. On Christopher's word a copy is kept under `outside/emulators/jones/`: the archive as fetched, its README beside it, and a note of where it came from and its hash. It is not pinned and nothing runs it.

Peter's paper of Wednesday 22 December.

- Trial 9, on the burned fourth writing: the lines of the fourth card. Charged at half an hour. It is also where he met the lock.
- Verified. The same keys, less the last turn, on both emulators with `outside/second`: the two agree, 33 keys and 131 characters.
- A second look, `32`, the A... key and `0`, was refused at the keyboard before anything was sent. No trial was made of it and none is charged.
- The price of the mend is in `inside/node/program-1-mend-c.txt`. It is a price and a sketch, not a listing. The room has counted nothing in it.
- The message for the pilot and the sector machine are proposals to Flores. Peter cites no witness in them. What he says of the PDP-8 family he marks as from memory, to be checked against the maker's books.

### Week 6, Thursday: the mend, the fifth card, Emilia at the mended machine and her condition

Flores's rulings of 27 December 2026 are in section 5. This is what the room did and found after them.

The draw. Request 0003 stands for the whole of week 6: the part rolled 75 of 100 and no chip died, and the street rolled 2 of 4 and was open. Nothing more was rolled.

The fifth writing.

- Peter wrote the mend alone, as ruled, and burned it on the Thursday of week 6. It is `inside/node/cifra-5.lst`. The room counted it and did not check it before it was burned: 316 bytes, 246 in the first PROM and 70 in the second, and 21 that differ from the fourth writing.
- Trial 10, the burned fifth writing at its first run, and trial 11, every case where the fifth card says the machine is silent, were made with `outside/trial` and charged at half an hour each. Their pages are in `inside/node/trials-week-6.txt`.
- Verified. Trial 10's keys and a break, on both emulators with `outside/second`: the two agree, 56 keys and moves and 247 characters.
- The mains is half tried. The node was switched off and on. A cut at the wall is not something the room's node has.

Emilia's sitting of Thursday.

- She sat at the fifth writing with the fifth card, `inside/node/tarjeta-5.txt`, through `outside/seat`. Sixty uses: 55 visits with keys, three looks at the page and two switchings off and on. Her word and her page are in `inside/node/emilia-sat-2.txt`.
- Her word is yes on one condition on the machine, and without it no. Flores ruled that a condition on the machine stops the bench and comes to him. The bench is stopped. His word is not given and the first program is not accepted.
- Her condition. She types a figure without the figure key and letters come out. She then presses the figure key and types `+?`. The node answers `produccion` and the figure it held before. It happened three times: `ypp+?` answered 450, `ippzb+?` answered 700, `opp+?` answered 800.
- Finding. It is true of the machine. The room played all her keys again at a seat of its own, in the same visits, and the three pages came out the same as hers, character for character.
- Finding. It is the fifth writing doing what was ruled. Letters are dropped, so a `+?` after them stands on a line with no figure, and a turn with no figure is an asking. Flores refused the node answering `zb` because an old figure answered after a forgotten key is taken for a yes. The mend leaves another road to the same answer. Peter did not see it when he priced the mend, and his check of the card tried only the cases where the machine is silent. He says so in his ledger.
- Peter's four ways and their prices are in `inside/node/program-1-answer-after-letters.txt`. They are estimates. Nothing is written. The room has counted nothing in them.
- She gave seven lines for the card, an eighth for as long as the condition is not met, and five wishes. Peter set each card line against her own page and made no trial for them. No sixth card is made until Flores rules.
- The sitting is charged at one hour: 54 turns, 312 keys and 197 seconds on the line come to 3,029 seconds with the seating. The count is the room's, from the replay. Her own sitting made 55 visits, because the replay joined two of them. Half a minute more does not change the hour.
- Finding. The ledger counts hours by the week and has no rule for a day. Peter reads Thursday as eight hours, of which six hours and five minutes are charged. A mend for her condition is six to eight hours with her sitting, by his estimate. It does not fit in what is left of Thursday, and Friday is closed. Whether that reading of a day is right is Christopher's.

What is wrong with the sitting.

- Finding. Rule 10's isolation was not met, and this time the sitter was given Flores's rulings. The tool that starts an agent copies the user's last messages into the new agent's context. The sitter's transcript shows three such copies before its brief. One is Flores's and Christopher's message of 27 December, whole. It holds the sentence "If she forgets the key and the node answers with the old figure, a worker who does not read walks away believing."
- The sitter also had the project's `CLAUDE.md` and a git status naming Peter's files, as before. It opened no file, and its sixty commands were all the seat. One departure from the brief: two of them were joined on one line.
- The sitter said this itself, and said how far it was led: the trials of the forgotten key it would have made in any case, and the late key it tried sooner and weighed heavier for having read Flores. Its judgement that the matter is the machine's and not the card's is where it says it was most likely leaned on.
- What stands without her. The three pages are the machine's, and the room has repeated them. Flores's own ruling of Wednesday names the behaviour and refuses it. So the stop does not rest on her judgement alone.
- What does not stand. That an unprompted worker would have found it, or would have called it the machine's.
- A sitter started by this tool cannot be kept from the user's last messages. Whether the sitting counts, and how the next sitter is started, are Christopher's. The room has changed no tool.

Quintana's answer.

- The room's draft is `outside/letters/quintana-answer-draft.md`. Every line is marked found in the library, found in a witness, or invented. Nothing of it has reached Peter. It waits for Christopher, line by line.
- A lookup read the sources on Havana's machine. The room checked its library quotations against the text of the scans the lookup kept, and found each. It has not read the scans as page images.
- Verified in the library. The CID-201 had a ferrite core memory of 4,096 twelve-bit words with a cycle of 1.5 microseconds, serial arithmetic, 59 instructions and an add time of 40 microseconds. Boletín del Centro de Cálculo de la Universidad de Madrid no. 17, December 1971. It was finished in April 1970, and eighteen of the 201-A had been built by early 1972. Carnota, Economía y Desarrollo no. 9, January to February 1972. Its teleprinter and its tape reader ran at seven characters a second. The same bulletin.
- Finding. No document dated on or before March 1972 names Japan as the source of the parts, or names the maker's model that was followed. Both rest on witnesses. "8/S" is one later writer's deduction. Section 5's line that one Cuban source describes Havana's machine as following the 8/S rests on that.
- Finding. By the witnesses Havana's machine shares the maker's memory instructions and nothing else, has no interrupt, and did not run FOCAL as issued: the language was written again. A Santiago copy of Havana's drawings would not run the 1969 tape the seal names. This bears on which model is copied. It is Flores's and is not settled here.
- Finding. By the witnesses Havana's teleprinter was a five-unit machine. Havana answered Peter's question of the two tapes with five-unit tape throughout.
- Finding. The register of departures says no link between Cuba and the Chilean project is known. That is still so of the project. Of the two countries it is not: Datamation, December 1973, page 71, says "three CID machines were given to Chilean universities in exchange for software development", hedged with "seems", and credits a table to a 1972 report by a professor of the Universidad de Concepción on a visit to Havana. Witness. The room read the sentence in the text of the scan. No Chilean source was found that confirms it. The register is not changed.
- Not found: who made the core planes and what they cost, where any drawing of the machine is held, and how the parts were paid for.

Still running when this was written: the lookups for the handbooks and for exact replay on Open SIMH. Nothing is pinned.

### Spike 2 begun: the pin, exact replay, what an 8/S did not have, and the maker's books

Done on 27 December 2026, on Christopher's word of 22 December. Flores has not chosen the model. What follows takes the 8/S as the serial machine to stand for, because Christopher named it. It settles nothing for Flores.

The pin.

- Open SIMH is pinned at commit `87eb7d5e96f9ce0ee6ac183e20160e5c486b0712`, in `outside/emulators/opensimh.pin`. `outside/emulators/build` fetches it at that commit, checks that nothing in it is edited, and builds its PDP-8 with its own make. It is never committed here. Its licence is in its own `LICENSE.txt`: an MIT licence with a clause on the authors' names.
- Its make leaves a folder `BIN` and a file `.git-commit-id` in its tree. Its own `.gitignore` names both. The room's log of the make goes into `BIN`.
- The harness is `outside/harness/sector.py`. It loads a program of the room's own at 200 and starts it. It does nothing else. The checks are `outside/checks/test_sector.py`. `outside/spike0` runs 119 checks.

Exact replay.

- Verified. The same program and the same keys give the same run to the instruction: the same printing, the same count of instructions at each key and at the end, the same registers and the same 4,096 words of core. Eight runs at once give what one alone gives.
- A run replays because nothing in it comes from the host. No key is typed at the simulator. Each key is put into the keyboard's buffer and its flag raised while the machine is stopped at a count of instructions. The simulator is started with an empty environment, in an empty folder, with no terminal.
- Finding. The simulator's own way of sending keys does not replay. A lookup sent the same keys five times and the first landed at 431,035, 471,699, 485,437, 72,887 and 27,732 instructions. Keys are delivered on a clock tick whose length the simulator measures from the host when it starts. The room does not use it.
- Finding. The simulator measures the host's speed by running a small program in the simulated machine, and leaves it there: words at 100 to 106, a count at 112 that differs from start to start, and the program counter at 102. The harness clears core and the registers before it loads.
- Finding. The simulator's clock cannot be switched off, and its flag rises by the host's time. A lookup saw it rise at between 744,016 and 816,960 instructions over twelve starts. A program sees it only if it executes 6130 to 6137. The harness stops the run before any of those is obeyed, and refuses it.
- Finding. A key left unread is overrun after half a second of the host's time. The harness never offers a key while the keyboard's flag is up.
- Finding. The simulator obeys a file `simh.ini` in the home folder or the folder it starts in, and takes defaults from the environment. Hence the empty folder and the empty environment.
- Verified in scratch, not in the checks: FOCAL, 1969, tape DEC-08-AJAE-PB, on the room's build at the pin, twice. The printing, the counts at 49 keys, the end at 1,020,161 instructions and the whole of core were the same both times, and the same as the lookup's 28 runs under load. The session typed 2+2, a loop of three, and FSIN(1), and printed 4.0000, 1.0000 to 3.0000 and 0.8415.
- Not established: replay on another host or another compiler. One machine was used. The tape is not fetched by the build and nothing in the checks runs it. It carries no licence.
- Finding. This tape has no opening dialogue. Started at 200 it prints its `*` after 1,381 instructions. An earlier lookup said both cores printed "the same opening dialogue". The room's own two runs printed none. The manual describes one, with its questions on which functions to keep.

What an 8/S did not have.

- The record is `outside/catalogue/sector.toml`. Each entry gives the 8/E's feature, where the maker says the 8/E has it, and where the maker says the 8/S has not. All are from the library: the PDP-8/E Small Computer Handbook of 1971 and the PDP-8/S Users Handbook, F-85/S, of 1966.
- Refused: the byte swap, 7002. An increment and a rotate in one operate. The MQ register and every group 3 operate. The six processor instructions 6000 and 6003 to 6007. The teleprinter's four added instructions 6030, 6035, 6040 and 6045. 274 words in all, with the clock's eight.
- Verified by the room on the page: the 8/S handbook's page 11, "The operate instruction consists of two groups of microinstructions" and "a rotate operation (bits 8, 9, or 10) may not be combined with the increment AC operation (bit 11)". Its page 27: the two interrupt instructions, ION 6001 and IOF 6002. Its page 29: SMP 6101 and CMP 6104.
- Verified by the room in the scan's text: the 8/E handbook's list "Differences between PDP-8/E and its predecessors", and its four teleprinter codes. The rest of what the lookup read, the room has not.
- The refusal is made when the word is executed, and not when the machine is built. A word in core is an instruction only when the machine comes to it. The simulator stops before the word is obeyed. Nothing in the simulator is edited.
- Verified. Each entry is refused, and what an 8/S had is obeyed. The record was written before its checks, which is the wrong order. The room then took two entries out of a copy of the record, and the checks failed on both.
- Verified in scratch. FOCAL, 1969, in the session above, comes to none of the 274 words. Its printing and its count are unchanged with every one of them made a stop.
- Not refused: more than 4,096 words. An 8/S could have them, by its option MC8S. The room's machine is given 4,096.
- Not found in the maker's books: a sentence that the 8/S cannot take the extended arithmetic. Its handbook has no such chapter and no MQ.

What the stand-in cannot be made to do. Each is a finding about the emulator, and nothing leans on it.

- An 8/S has a thirteenth bit of parity in every word, and two instructions for it. SMP, 6101, skips when there is no error. The stand-in has no parity and does not skip. FOCAL executes 6101 once at each interrupt, with a no-operation after it. So on this tape the two machines come to the same place, and the 8/S executes one instruction fewer at each interrupt.
- On the 8/E a skip on a device's flag "can no longer be microprogrammed with the other IOTs of the same device code". On an 8/S it could. A program that does so behaves otherwise on the stand-in. Nothing stops it.
- With 4,096 words the stand-in still obeys the instructions that change the field. A read from a field that is not there gives 0 and a write is dropped. An 8/S without the option has no such instructions.
- The stand-in's printer drops the top bit and raises small letters, by default. FOCAL sent 119 characters and 118 reached the page.

How its speed will be held. Not built.

- The stand-in counts instructions, one for each fetched. It has no times. It cannot be made to run at a serial machine's times without editing, and it is not edited. Its own brake uses the host's clock and would end replay.
- So the speed is held by account and not by slowing. Two parts.
- The price of a run. Every word executed is counted, and each count is multiplied by the 8/S handbook's time for that instruction and its addressing. In microseconds, direct, indirect and through an auto-index: AND and TAD 36, 54 and 72. ISZ 54, 72 and 90. DCA and JMS 46, 64 and 82. JMP 28, 46 and 64. An IOT 38. A group 1 operate 28 and a group 2 operate 38. An interrupt, which the stand-in does not count, 32.2 by the maintenance manual. The sum is the serial machine's seconds for that run. A lookup made the count on FOCAL with the simulator's own counted stops: the tally summed to the simulator's count exactly, the run replayed, and it took 2.3 times as long.
- What the program can see of time. A program on this machine has no clock but its devices. The printer's and the line's delays are counts of instructions in the stand-in. They will be set from the serial machine's rate: a tenth of a second for a Teletype character, or 150 milliseconds for a character at 50 baud, divided by the mean time of an instruction in the program that is running, taken from its own tally.
- What this does not give. A flat rate is not a model. Instructions run from 28 to 90 microseconds, so a stretch of pure arithmetic and a stretch of waiting pass at the wrong rate against the printer. The handbook and the maintenance manual disagree by about a tenth, and both say their times are "for reference only". Nothing here models the serial adder.
- Finding. An addition on the 8/S takes 36 microseconds, and one on Havana's machine 40. Both from the library. No period document says which model Havana followed. Its speed says a serial one.

The maker's books.

- The record is `outside/library/handbooks.toml`: 38 scans, 35 on the library shelf and 3 witnesses, each with its date as the document prints it and where the date was read. `outside/library/fetch` brings each and checks it against its hash. The scans are 401 megabytes and other people's. They are not committed. They are on this machine, under `outside/library/scans`, which git does not see.
- Peter may read them from week 9. Nothing of them is under `inside/`. His prices for ordering them rest on the maker's advertisements and on the prices printed on the manuals.
- Verified by the lookup on the page, and three pages by the room: the 8/S is "a one-address, fixed word length, serial computer using a word length of 12-bits plus parity", with an 8-microsecond memory cycle. Users Handbook F-85/S, 1966.
- Verified by the lookup on the page: "FOCAL operates on a 4K PDP-8/I, -8/L, -8/S, -8, -12, -5, or LINC-8 Computer with a 33 ASR Teletype." It leaves about 700 locations with every function kept, about 900 without the logarithm, exponential and arctangent, and about 1,100 without the sine and cosine as well. Its random function is "nonstatistical" and "uses the FOCAL program itself as a table of random numbers". FOCAL-8 Programming Manual, DEC-08-AJAD-D, printing of January 1970. Two of spike 2's questions are answered on paper. The room has measured neither.
- Finding. Five-unit code. Every console teleprinter of the family is an eight-unit machine at device codes 03 and 04. The maker offered five units on line options only: PT08X, and the 680 system, with "5 bit, 50 baud: 1 start bit, 5 data bits, 1.42-unit stop element" and the Siemens 100 in its table of machines served. Communications catalogue, 1968. No five-channel tape reader or punch for any PDP-8 was found.
- Finding. A binary tape of the maker's uses all eight channels: six of data and two that mark the frame. Binary Loader, DEC-08-LBAA-D, 1967. A five-unit reader cannot carry a frame of it. That last is the lookup's inference from the format.
- Prices found on the documents: FOCAL-8 manual $2.00, Advanced FOCAL specification $5.00, PAL III $1.00, MACRO-8 $3.00, the paper tape guide $3.00. The Small Computer Handbook was free on request, by the maker's advertisements of October 1966 and November 1967. Witness: the maker's index of July 1972 prices the 8/S maintenance manual at $50.00 and the 8/S handbook at $1.00. No price list for the books dated 1971 or earlier was found.
- Air post to Chile, March 1971: printed matter 50 cents for the first two ounces and 20 cents for each two more. Federal Register, 4 March 1971. Whether it changed by December was not checked.
- Not found: a price list naming the 8/S or its options, a count of its modules, and an instructions-a-second figure in print.

### Week 7 opens

- Christopher closed week 6 and opened week 7 on 27 December 2026. Flores had not ruled on Emilia's condition, so his word was not given in week 6 and week 7 has no milestone feast.
- The draw. Request 0004, on Christopher's number 564232: the part rolled 73 of 100 and no chip dies. The street rolled 3 of 4 and is open. Which and more were not rolled. Week 7 has forty hours.
- Finding. The draw was made out of order. The rule is that the room pushes the request and Christopher then gives his number. This time the number came first: the room had asked whether to push the request, and the answer carried the six throws. The room wrote the request knowing the number. The tool does not catch this. It proves the request was pushed before the draw was run, not before the number was given.
- What limits the harm. The request's dice are the ones the rules fix for a marked week with no feast, the same four as week 6. A roll also hangs on the request's commit, which the room made once and pushed before working out any roll. That last is the room's word. Nothing proves it.
- Whether the draw stands is Christopher's. A draw is not rolled again.
- Peter's bench stays stopped for Flores. His ledger opens week 7 with no hours charged.

### Week 7, Monday: the sixth writing, the mains at the wall, order 2, and the room's tools for them

Flores and Christopher ruled again on 27 December 2026. The rulings are in sections 5, 7 and 8.

Peter's Monday.

- The sixth writing, `inside/node/cifra-6.lst`, is 340 bytes, and 27 differ from the fifth. Peter priced the mend at 22 to 28. It was burned in campaign time on Monday 27 December 1971 and ran at its first trial.
- Finding. Peter's first draft was wrong and was never burned. It held the node's count of her case at letters on a dead line, so that after the line key her figures would have been taken for letters. He found it on paper. The room had counted that draft's bytes, 24, and run nothing.
- Verified. Trial 12: Emilia's three cases of Thursday are silent, the line keys bring the machine back, and a space typed in letters kills nothing. Trial 14: every heading of the sixth card, where the machine answers and where it is silent. On the same keys the two emulators agree: 85 keys and moves, 259 characters printed.
- Verified. Trial 13: the mains off at the wall with a figure held. The figure is lost. When the mains come back her page shows `+?` unasked, and `produccion` alone when she asks. The two emulators agree: 17 keys and moves, 95 characters.
- Finding, and Flores's to rule. A break in the loop wakes a dead line as a line key does. Letters, a break, the 1... key and `+?` is answered with the figure held. No key of hers makes a break. Peter prices closing it at about eight bytes and an erase of the second PROM.
- Order 2 is closed on the ministry's form: one whole node and two blank PROMs, 108 pieces and two lots, $2,482.80 with the trip. `outside/order` passes it for week 7 with no line refused and none admitted. It is due at the start of week 10, and its suitcase is drawn then.
- Finding. Peter's price for the pilot's message no longer has seventy bytes over. Counted from 340 bytes the plain sum is 460 to 535 against 512. He expects 410 to 485 and promises nothing until it is written. `inside/pilot-message-3.txt`.

What the room built for it. Each was a failing check first unless it says otherwise.

- A trial takes the mains off at the wall and puts them on: `<mains off at the wall>` and `<mains on at the wall>`, on both emulators. Off, the node is stopped. On, a new one is started with the same PROMs. Her page is the same page and her lock is where she left it.
- Finding. The room shows nothing of what her printer does while the loop is dead. The loop's supply is the node's, so a real machine has no current then. The room has no record of what a T100 prints on a dead loop. Peter's page says "not noted", and no claim rests on it.
- Finding. On both emulators a node that wakes has empty RAM. A real 4002 wakes with anything, until reset clears it. The room has not found in the maker's books how long reset must be held to clear a 4002, and Peter's program does not lean on a clean RAM: it writes the one cell it reads before a figure is held.
- The wall plug is not at her seat: her seat refuses the two moves, as it refuses the hand switch. Not seen to fail first: the check was written first and misplaced, so it never ran until the mend was in.
- The order check read no line that comes to less than a dollar, such as `.77`. It was the check's fault and not the order's. Mended.
- `outside/draw` now refuses a number unless a pushed commit later than the request's own adds the request to the log's list of those waiting. A row the commit only inherited does not count: a helper found that hole in the first mend, and it is closed. 26 checks.
- Finding. The tool still cannot know when Christopher gave his number. It proves the asking was recorded before the draw was run. The rest is the room's word and his.

- `outside/spike0` runs 168 checks and passes. `outside/faults` was not run again: the wiring was not touched. One check was added on Tuesday, for the dead loop: 169.
- `outside/emulators/build` was run whole afterwards and ended well. FOCAL's tape was already in place, so the build checked its hash and did not fetch it. The fetch itself was tried by hand by the helper: absent, present, a spoiled copy and a dead address.

Emilia at the machine mended a second time, by way A.

- The sitter was a separate headless session, started by `outside/sit` in a new folder that held the card and nothing else. It read no settings of the user's or the project's. It had no built-in tool. Its only tools were `outside/keyboard`: strike, page, and off and on. Every request it sent went through `outside/harness/wire.py` and was written down whole: 43 requests.
- The first start never reached her: the command gave the session a path it could not find from her folder. Mended, and started again. The machine had not been touched.
- Verified, by reading the 43 requests back. What she was given, her own turns and the machine's answers apart: the brief; three lines of system text, of which one is the room's and two are the tool's own; the three tools and a placeholder the tool adds; a note that gives the account's address of electronic mail; a block that gives her folder's path, the system, the model and the date; three nudges to say what she was doing; and one notice that an answer of hers had been cut off. No word of the project is in any of it. The listing is `outside/sittings/week-7/given.txt`, with the address struck out.
- For Christopher. The address and the date are not the card or her keyboard. The date is 27 December 2026 and her brief says December 1971. Neither says anything of the machine. The room found no way to start a session without them.
- She used her keyboard 43 times: 38 strikes, 4 looks at the page, and off and on once. She used nothing else, and there was nothing else to use.
- Her word: "Yes, with conditions on the card." Conditions on the machine: "None." Seven lines for the card and four wishes. Her report is `outside/sittings/week-7/report.txt`, whole. Peter's page is `inside/node/emilia-sat-3.txt`.
- Verified. All her keys were played again at a separate seat. Both pages came out as in her report: 38 turns, 208 keys, 122 seconds on the line. Three quarters of an hour is charged.
- Finding. The room looked at her seat once while she sat, with its own count. That plays the sitting again and writes the same keys back, and could have lost a visit of hers made in the same moment. The seat's kept keys match her strikes key for key, so none was lost. The room does not look at a seat in use again.
- Finding. She tried Thursday's condition four ways without being told of it: letters, then the 1... key, then `+?`. The machine was silent each time.
- Flores ruled that if her yes carries no condition on the machine his word is given. Christopher ruled that her word counts only when he has seen her context. So the first program is not yet written as accepted, and no milestone feast is due until it is.

The sector machine's stand-in.

- FOCAL's tape is fetched by the build from `pdp8online.com` by its hash and never committed. `outside/emulators/focal.pin`. A fresh download matched.
- Verified. FOCAL runs in the checks. `TYPE 2+2` answers 4.0000, the same session twice is the same run to the instruction, and the session comes to no refused word.
- A run is priced from a count of every word it executed, each at the maker's time for an 8/S. The times are in `outside/catalogue/sector.toml` with their pages. Built before any run is charged, as Christopher ruled. None has been charged.
- Verified. The count sums to the simulator's own: 207,196 instructions for `TYPE 2+2`, 7.10 seconds of a serial machine. The lookup's four lines: 1,020,161 instructions, 35.00 seconds. Most of both is the harness's own wait of 20,000 instructions between keys.
- Finding. What the price cannot see. An indirect word that names locations 10 to 17 of the page it is in auto-indexes only on page 0. The count is by word and cannot tell, so it charges plain indirection and says how many times: 51 in the four lines, at most 18 microseconds each. It cannot see device time or typing time.
- For Christopher. The handbook's times rest on a processor cycle of 10 microseconds and a memory cycle of 8. The maintenance manual's 32.2 for an interrupt rests on a memory cycle of 6.3. On the handbook's footing an interrupt would be 36. The room used 32.2, as the earlier finding had it.
- Verified. A counted stop set after a refusal on the same word replaces the refusal, and the word is obeyed. The harness sets its counts first. The lookup's own counted run had set them last, so it ran with no refusal in force.

The parity instructions, 6101 and 6104. Christopher ruled that the record does not refuse them, since an 8/S obeys them.

- Verified on the page. The 8/S handbook, F-85/S, chapter 5, page 29: every word in memory is 13 bits, 12 of data and one of parity. SMP, 6101, skips the next instruction when the memory parity error flag is 0. CMP, 6104, clears the flag. Both take 38 microseconds.
- Finding. The handbook does not say what an 8/S without parity does, because it describes none. Parity is in the machine: page 2 has "a word length of 12-bits plus parity". Page 30 calls it "this option" once, in words carried over from the larger machine's book. The 8/L's handbook of 1968 does make it an option, MP8/L.
- Verified, in the pinned source and by two checks. To Open SIMH's PDP-8, device 10 is the power-fail option. 6101 does nothing and never skips. 6104 does nothing, and would stop the machine only if it were told to stop on an undefined instruction, which the harness does not ask.
- So the difference is one-sided. A program that puts a jump to its error routine after SMP goes to the error routine on the stand-in and past it on an 8/S. FOCAL puts a no-operation there, so FOCAL comes to the same place on both. It is in section 12.

Quintana's answer. Christopher settles the draft line by line. Until then:

- Finding, entered again at Christopher's word. By the witnesses Havana's machine shares the maker's memory instructions and nothing else, has no interrupt, and did not run FOCAL as issued. "8/S" rests on one later writer's deduction. The findings and their sources are under "Week 6, Thursday" above.
- Three lines lean on one or the other and are marked as under review, with no word changed: section 3's line for the sector machine in phase 0, and section 5's two lines on the sector tier and on which model is copied. Nothing of this reaches Peter before week 9.

Sebastián's page.

- Finding. The room cannot write it from the library shelf. The table's 54 rows were not found: only its title, its date and its size, from witnesses. No list of plants dated in 1971 was found. No branch has thirty plants in the state's hands at the end of 1971: textiles has about twenty, cement three of four, beet sugar five.
- A draft is at `outside/letters/sebastian-pilot-sector-draft.md`, every line marked library, witness, inferred or invented. It waits for Christopher. Nothing of it is under `inside/`.

### Week 7, Tuesday to Friday: her word counts, the seventh card, the dead loop, and the papers placed

Ruled by Christopher on 27 December 2026, after he had read her context.

- **[settled]** Her word counts. The context holds her brief, the card, the seat and nothing of the project. What she could see that a worker could not is entered in section 12: the true date and an address of electronic mail.
- **[settled]** An interrupt on the serial machine is priced at the maintenance manual's 32.2 microseconds. The record already carried it.
- **[settled]** ODEPLAN's industrial codes stand for the table's manufacturing rows until the table is found. The lookup for the table's 54 rows stays owed. The departure is in section 12.
- **[settled]** Quintana's answer. Every line marked found stands as drafted, library or witness. Where two witnesses disagree he gives the range or leaves out the day. The invented lines are settled one by one and entered in section 12. The letter is in his voice, in Spanish, with a translation under it, dated 4 January 1972: `inside/letter-from-quintana.txt`. Peter reads it at the start of week 9, with the handbooks, and not before.
- **[settled]** The milestone feast is taken at the start of week 8: three days, and the die for more in that week's request.

Peter's week, as his papers have it.

- Trial 15 tried Emilia's seven lines at the machine. Each is true but half of one. "Con una sola, lo nuevo sale encima de lo viejo y no se puede leer" is true of the carriage return alone. With the line feed alone the new figure is on the next line and can be read. Peter left her words as she wrote them and said so in the check.
- Finding. The room ran trial 15 twice, with the same keys, on either side of a break in its own work. The two pages are the same. Peter made one trial and is charged for one.
- Finding. Peter's trials page of Monday left out trial 14, though his ledger charged it and the sixth card's check cited it. It is set down after trial 13, from the room's record of the run. Nothing committed was amended.
- Finding. A commit of Peter's named his ledger and a note that it did not hold: a step of the room's had failed before the commit was made. The next commit holds them and says so.
- The name in `inside/handbooks-priced.txt`. Section 2 gives the rule to Armando: nothing ships that Chilean staff cannot rebuild in Santiago from period documentation. Quintana's line in the cast has the words "working from a book", as his concern and not as a rule. So the name was wrong for the rule, and Peter says so in a note after the page.
- The battery is drawn as sheet 6, `inside/node/sheet-6-battery.txt`: the whole node floated on two accumulators, and reset pulled and held before either rail can fall out of its window. Five stages, charged at five hours. Peter drew the whole node and not the RAM alone because the data sheet of November 1971 gives no figure for a 4002 that keeps its contents on less than its full supply and clock. The room has not checked that against the sheet. Nothing of it has been tried.
- The pilot's program is on paper in part: `inside/node/informe.lst`. 388 bytes are in the listing and 211 differ from the sixth writing, which is what was charged: 26 hours 23 minutes. The end of her turn is not written. No byte of it has run, and none can before week 10.
- The room counted the bytes and the bytes that differ. It did not check the listing or run it.
- Week 7 closed with 38 hours 59 minutes charged.

Her machine on a dead loop. Christopher asked what the Siemens description says, and for the trial to show it.

- A lookup read Siemens' description of December 1964 and the operating instructions of March 1965, both on the library shelf. The room checked five of its quotations against the description's own text layer. It has not read the page images.
- Finding. Neither document has a sentence for a loop with no current. The words for a broken line and for continuous no-current do not occur in either.
- What the description does say. With the machine switched on the motor runs and the receiving magnet is held by the rest current (section 3). A start step of no current lets the armature fall and starts the receiver's shaft. In the stop step the magnet holds the armature again, and the shaft stops at the end of its turn (section 5.32). Sign 32 is five steps of no current. It has no character in either case, it is not allowed in international working, and its key is normally locked (figure 8, section 5.1). It is one of ten special functions, each of which can be set to move the carriage or not (section 5.49).
- The room's step from that, and not the book's: with no current nothing holds the armature at the stop step, so the receiver turns on, takes sign 32 at every turn and prints nothing. The description does not say what the eighth special function does on the plain machine, or whether the carriage moves for it.
- Mended, failing check first. `outside/trial` now says under the mains taken off that her machine runs on and takes the sign that has no character at every turn. Her page gets nothing from it. The room leaves the carriage where it was. For a program that begins with a carriage return, as both of Peter's do, the page is the same either way.
- The motor. The plain two-wire arrangement of figure 49 shows the motor across the mains with no switch. An attachment stops the motor after 30 to 67 seconds without signals and starts it again when the armature falls (section 9). There was no such unit in the crate, by the ruling of 20 December 2026. In trial 13 her machine was on another plug and stayed on.
- Not found: what the machine does when the current returns, and any lock on her keys that follows the line current.

Sebastián's page and Quintana's letter.

- Sebastián's page is on Peter's desk as `inside/pilot-sector-sebastian.txt`, with all three candidates as drafted, no mark of shelf on any line, and the reason Flores chose the first. The room's draft, with every line marked, stays at `outside/letters/sebastian-pilot-sector-draft.md`.
- The letter holds one line that is in neither the draft nor the settlement: "How long the second took I do not answer here." Christopher ruled that it is left unanswered. Peter's letter had asked him to say which questions he could not answer on paper, so the room had him say so. It is the room's wording.
- How it was paid is left out, as settled. Peter did not ask it.

### Week 8: the feast takes the week, the data sheet on the shelf, accumulators, and the line

Ruled by Christopher on 27 December 2026, with his throws for request 0005.

- **[settled]** The line of section 3 on a later document is settled.
- **[settled]** On a dead loop the carriage of her machine stays where it was and nothing prints. It rests on no document. It is entered in section 12.
- **[settled]** The room's one added line in Quintana's letter stands, and so does its date, 4 January 1972.
- **[settled]** The telephone company's answer is drafted outside the seal, from the library and the witnesses, with every line marked. Christopher settles it line by line before week 10, and nothing of it reaches Peter first.
- **[settled]** The slips of week 7 are noted and nothing is charged again.

The draw and the week.

- Week 8's draw: no part died, the street was open, and the milestone feast's die for more gave six, the whole week. The log is `outside/draws.md`.
- So the bench was closed from Monday 3 to Friday 7 January 1972. Nothing was built, written, burned or tried, and nothing is charged. Peter's ledger has the week at no hours.
- Flores's rulings of the same message are in section 5. They reach Peter on the Monday. What he asked of Peter is owed: which parts to carry more of, whether sheet 6 can be built from the spares, what Armando would ask about a battery, the page for the telephone company, and the word to Emilia.
- Finding. Flores asked for the page for the telephone company "this week", before the throws were made. The feast rule says nothing is written on a closed day. The room read that as covering paper that is not charged, and Peter wrote nothing. Whether paper that costs no hours may be dated in a week closed by a feast is not ruled. It is in section 13.
- Request 0006, for week 9, is pushed and waits for a number. Week 9 is not marked, so its street die has twenty sides.

The data sheet. Christopher asked for it on the shelf and for Peter's claim to be checked.

- Verified by reading the pages. Intel's MCS-4 data sheet of November 1971 is on the shelf by its hash, in `outside/library/handbooks.toml`. The room read all twelve pages on the image, at 100 dots to the inch. The scan carries a stamp of 13 December 1971.
- Peter's claim on sheet 6 is that the sheet gives the 4002 one supply of 15 volts within 5 per cent and its two clock phases and SYNC, that it has no figure for a RAM that keeps its contents on less, and that a 1 on RESET clears the RAM. It stands.
- Page 7: "VDD = -15V ±5%", with the two clock times, for every figure in the table. Page 8 draws the supply current at 14.25, 15.0 and 15.75 volts and at no other. No page has a figure for a lower supply, for a stopped clock or for keeping data.
- Page 2 says more than Peter did. "Timing is internally generated using two clock signals, φ1 and φ2, and a sync signal provided by the 4004. Internal refresh circuitry maintains data levels in the cells." Page 1 has "2-Phase Dynamic Operation". So the cells are kept by the clock. That is the sheet's own reason why a battery for the RAM alone cannot be drawn from it.
- Page 2: "When the external RESET signal goes low, the memory and all static flip-flops (including the output registers) will be cleared. To fully clear the memory the RESET signal must be maintained for at least 32 memory cycles (32 x 8 clock periods)." Peter's sheets do not give that time. At his clock it is 256 periods, about four tenths of a millisecond. Sheet 3 holds RESET for about a second at switching on, and sheet 6 holds it until the supplies return. A reset shorter than that would leave figures in the RAM. The room has not looked for one.
- Finding. `outside/library/fetch` was refused by the archive on 27 December 2026, with the answer 403, both for this sheet and for a book already on the shelf. The archive's mirror answered. The new record points at the mirror. Thirty older records point at the archive itself. The scans already fetched still check by their hashes, 39 of 39. A fresh fetch of those thirty would fail today. Whether the records are moved to the mirror is in section 13.

Accumulators. Flores ruled that they are found in Santiago. Christopher asked for a dated source.

- Finding, from the library, read by the room on the image. La Nación of 11 December 1971, page 14, has the notice of a union formed in Santiago on 7 December 1971 at the "Fábrica de Baterías Metropolitan Ltda." The room read the notice. The date and page of the issue are the lookup's.
- Finding, from the library, read by the room on the image. La Nación of 15 March 1972, page 1: 1,617 batteries were requisitioned at "la Industria Helvetia", which had stopped delivering to its distributors. The lookup gives the rest of the sentence as "de Santiago y de provincias", and the address as Gaspar Villarroel 1930. The workers said production had fallen "de 18.368 en 1970 a 16.677 en 1971". The paper prints no unit. Inspectors had found it charging 55 per cent over the price in February.
- Finding, from the library, by the lookup. A parts shop in 10 de Julio advertised "Baterías Helvetia" in La Nación in 1967 and 1968. A list of companies of 28 February 1970 has "Acumuladores Helvetia S.A." That one was read in the text only.
- So batteries were made in Santiago in 1971, by at least two makers, and one of them sold through distributors there until early 1972. That is as far as the sources go.
- Not found: a voltage, a price in escudos, or an advertisement of 1971 offering one for sale. The lookup searched the text of 456 issues of La Nación and says the small advertisements read badly by machine. It did not search the Diario Oficial.
- The paper of 15 March 1972 is later than week 8. Peter does not know of the requisition, or of a shortage, until that day. Forty accumulators for a pilot would be bought into it.

The line. The lookup for the telephone company's answer.

- The draft is `outside/letters/telephone-company-answer-draft.md`. It has fourteen lines marked invented and waits for Christopher.
- Finding, from the library, read by the room on the image. Telex is not a telephone company's. La Nación of 23 August 1971 carries ENTEL's own page, dated April 1971: "El servicio telex es atendido por Correos y Telégrafos. ENTEL provee el medio de transmisión". The international concessions are Correos y Telégrafos, ITT Comunicaciones Mundiales and Transradio Chilena.
- Finding, from the library, read by the room on the image. The tender of 1963 was for Correos y Telégrafos: 13 automatic exchanges, 3 manual tables, 146 channels of carrier telegraphy, 849 teleprinters, 15 tape punches, 15 automatic transmitters and 741 "teleconectadores". La Nación, 4 July 1963, page 23.
- Finding, from the library, read by the room on the image. The exchanges went to L M Ericsson of Sweden. The teleprinters and the carrier telegraphy went to Siemens. La Nación, 23 August 1971. So section 10's earlier line, that the state's telex equipment was bought from Siemens, is true of the machines and not of the exchanges.
- Finding, from the library, read by the room on the image. Exchanges were installed at Valparaíso, Concepción, Arica, Iquique, Antofagasta, Coquimbo, Viña del Mar, Santiago, Rancagua, San Fernando, Curicó, Talca, Linares, Cauquenes, Chillán, Los Angeles, Angol, Temuco, Valdivia and Punta Arenas. La Nación, 30 January 1970, page 1. Of the pilot's places, Santiago, Coquimbo, Concepción and Punta Arenas have one. Tomé, Chiguayante, Quillota and Llo-Lleo are not named anywhere as telex points.
- Finding, from the library, by the lookup. The network had room for 1,300 subscribers and about 500 in March 1970. Punta Arenas is reached by short wave: the microwave trunk ends at Puerto Montt. The counts of exchanges disagree: 13 and 3 in the tender, 20 at the opening, 16 and 3 in August 1971.
- Finding, from the library, read by the room on the image. La Nación of 20 January 1972, page 4, "CORFO se comunica con las industrias textiles": six telex machines are in CORFO's central building, and four are joined directly to Fabrilana, Progreso, Rayón Said and Algodones Hirmas. A fifth is joined to the textile committee. ENTEL and Correos installed it, and it is to be widened to every plant.
- All four are among the pilot's twenty. The pilot sector was chosen on 27 December 2026 without this. The paper is of the Thursday of week 10, so by the calendar's rule Peter learns of it that day. What it does to the pilot is Flores's and Christopher's.
- What the store's machines were for. The tender bought 849 teleprinters against about 500 subscribers. That three or four hundred were never issued is the room's step, and no library source counts the store. The tender has them as Correos y Telégrafos's. Medina, a witness, has 400 in store at ENTEL. Espejo, a witness, has about 500. Section 7 has the store as ENTEL's by Flores's ruling. Both are given.
- Not found: any Chilean figure for the line current, the voltage or the wires. Siemens gives 40 milliamperes single current for the machine. A Lorenz book of 1961 has a German exchange feeding the subscriber's line: about 5 milliamperes at rest, 40 on a call, a short break to say dial, and the current turned round on connection. A book of Telefonbau und Normalzeit has 20 milliamperes and 60 volts. Neither is Chile, and Chile's exchanges are Ericsson's. The two German books were read by the lookup in the text and are not on the shelf's record.
- Not found: a telex number for any of the twenty firms, a telex directory, tariffs, whose wire a subscriber's line is, and a book of Ericsson's.
- The lookup said an archive refused it Medina's dissertation and that it did not take the copy from elsewhere. Her book was seen only in a search excerpt.
- `outside/spike0` was run again: 169 checks. `outside/faults` was not run: the wiring was not touched.

### Week 9: the desk and the feast, the maker's books, the Telégrafo's answer, CORFO's telex, and the shelf at the mirror

Ruled by Christopher on 27 December 2026, with his throws for request 0006. His message was cut off in its fifteenth item, after the words "Move the thirty shelf records to the". The room took the item to end with the mirror, which was the question open in section 13. It took the stop from his two messages before: at a decision that is his, or when the week closes with the next request pushed. Anything he wrote after those words did not arrive.

- **[settled]** A feast closes the desk as well as the bench. No paper is dated in a week closed by a feast. Peter's page for Marcela is written on Monday 10 January, and the answer is on his desk at the start of week 11. It is in section 8.
- **[settled]** The answer on the line is written by an engineer of the Telégrafo del Estado, to whom Marcela was sent on. He is not named and is not added to the cast.
- **[settled]** Every line of the draft marked found or inferred stands as drafted. The invented lines are settled one by one. Each is in section 12.
- **[settled]** Where this document and Peter's papers say "the ENTEL store", they stand as written with a correction after them: the stock is the Telégrafo's.
- **[settled]** The answer is fitted to Peter's questions from the settled lines only. What they do not cover is answered "I do not know", or comes to Christopher first. It is in Spanish with a translation, dated for the start of week 11.
- **[settled]** CORFO's telex to the four mills is Flores's own act in the fiction. It is in section 5, on the calendar, and in section 12.
- The thirty shelf records at the archive are moved to its mirror. This is the room's reading of the item that was cut.

The draw and the week.

- Week 9's draw, on Christopher's number: no part died, and the street was open. The log is `outside/draws.md`.
- So Peter had forty hours. He charged 16 hours 8 minutes: one hour for a stage drawn, and 15 hours 8 minutes for 121 bytes written. Reading and pages that draw nothing are not charged.
- Flores's rulings of the same message are in section 5. Peter's answers are `inside/answers-week-9.txt`, the lamp is added after sheet 6, and his page on the model is `inside/model-for-santiago.txt`.
- Nothing ran in week 9. No blank PROM is on the bench until order 2 comes.
- Request 0007, for week 10, is pushed and waits for a number. The week is marked, for the march of Thursday 20 January, so its street die has four sides and a closing would begin on that Thursday. Order 2's suitcase is in the same request: 108 pieces and two lots, 110 units.

The maintenance manual's price.

- Finding, from a witness. The only price found for the PDP-8/S maintenance manual is in the maker's publications index of July 1972: $50.00. That is Flores's ceiling to the dollar. No document of 1971 prices it. It is in section 12.
- Peter's ledger has the book at 50.00 and 2.30 of air post at his own rate for twenty ounces: 52.30. The post is over the ceiling. He paid it under his rule for small lines and says so. Whether the ceiling held the post is Flores's.
- The seven other lines came as he priced them, 22.30. Phase 0 has 84.57 left.

The maker's books. Two lookups read what Peter sent for, so that his page could rest on pages and not on memory.

- Verified by the room on the image. Maintenance manual F-87S, fifth edition, October 1970, page 1-1: "In the processor all operations on words are serial". "All timing is synchronous, but processor and memory operate on separate clocks, which cannot run simultaneously. Thus every time that the processor requests memory access its clock stops; when the memory cycle is complete, the processor restarts." The processor has 12 bits and the memory 13 with parity. A processor cycle is 10.5 microseconds.
- Verified by the room on the image. Page 3-1: "although the manual drawings are complete for the standard computer, maintenance personnel should use the separate prints for work on the equipment".
- Verified by the room on the image. Page 1-2: six mounting panels of forty modules each. The table model weighs 84 pounds. "115 ± 17 Vac, 60 cycle (±2%), single phase". Memory cycles of 6.3 and 6.5 microseconds.
- Verified by the room on the image. Drawing A-59, the teleprinter transmitter card W707: "IC'S ARE MOTOROLA 700 SERIES PLASTIC". It has a link marked "REMOVE FOR 5 BIT", a selector for 5, 6, 7 or 8 bits, and a stop of 1 or 1.5 units. So the maker's own card sends five units.
- Finding, by the lookup, not checked by the room. The slot chart D-MU-8S-0-26 labels every slot. The lookup counted 197 cards on it, 46 of them the two-flip-flop card R202. The book prints no count and no parts list. The room saw the chart and did not count it.
- Finding, by the lookup. The book prints twelve logic sheets, two flow charts and the circuits of the cards with their values. It does not print the wire list, the parts lists, or the circuits of the memory's cards G803, G607 and G608. The transistors carry the maker's own numbers.
- Finding, by the lookup. No integrated circuit is in the processor or the memory. The only ones are on the two teleprinter cards.
- Finding, by the lookup. The two books disagree on times. The manual has 32.2 microseconds for TAD direct, and the Small Computer Handbook has 36. Section 10 already carries both footings.
- Finding, by the lookup. The stack has thirteen planes of 64 by 64 and four wires, or six and a half mats of 64 by 128 from serial 200. The manual says how the memory is adjusted and not how a stack is made.
- Finding, by the lookup. Fifty cycles is in the manual only as two titles in the drawing index. No other mains voltage is given.
- Finding, by the lookup, not checked by the room. The PDP-8/E handbook of 1971 has block diagrams and the bus, and no logic of the processor or the memory. It names no maintenance manual. Its teleprinter control is for eight bits at 110 bauds, with other rates "upon special order". Nothing in it is five-unit.
- Finding, by the lookup, not checked by the room. FOCAL's manual of January 1970 names the 8/S among its machines and leaves the user about 700 locations. The Advanced FOCAL specification of April 1969 gives the four locations to change "To run FOCAL without interrupts". The listing is sold apart, and its price was not found. Every tape of the maker's is eight-channel.
- The 8/E maintenance manual on the shelf is a witness, of February 1973, and Peter does not have it. The 8/I and 8/L maintenance manuals are on the library shelf, and he did not send for them. His page says he set the 8/E aside on its handbook alone, and that he has read no maintenance book of a parallel machine.
- Peter's count of packages, 160 to 215 and the memory's electronics, is his own, from the card counts. The room has not checked it.

The pilot's program.

- `inside/node/informe-2.lst` is the pilot's program whole on paper: 494 bytes, eighteen cells free, in two PROMs. The room counted the bytes and the bytes that differ by address from the first writing in part, 121. It has not checked the listing or run it.
- It is six bytes under the 500 of Flores's ruling. Peter settled three things inside that ruling and says so in the listing and the ledger: item 0 is five figures or it is silence, an item not keyed has no line in the whole report, and the start empties the store.

The line.

- Peter's page is `inside/line-questions.txt`, dated Monday 10 January 1972, under eight heads.
- The answer is `inside/letter-from-the-telegrafo.txt`, dated 24 January 1972, in Spanish with a translation. Peter does not read it before week 11. The room wrote it from the settled lines and from nothing else.
- Eight things Peter asked are answered "I do not know": the number of each mill, the volts on the line, whether a subscriber's machine prints what it sends, whether a description of the teleconectador may be read, what happens to a machine that does not answer the exchange, whether a call has a limit, what permanent circuit can be had outside Santiago, and whether a line to the bench can be had.
- Left out of the answer, though they stand in the draft: the twenty milliamperes of another German maker, the short break that says dial, and the clearing signal of 300 to 1,000 milliseconds, which is a witness. The ruled line has forty, names no sign to dial, and has a second or two.
- Left out because it was not ruled: that the teleconectador belongs to the service. The draft marked that clause invented.
- Finding. Peter asked whether the number is dialled or keyed. The answer says dialled, from Siemens' instructions, which the room read. The draft also carries, as found by a search excerpt only, that Ericsson's national networks took the number from the keyboard. The two disagree, and the exchanges were Ericsson's. The answer leaves the second out. It is in section 13.
- Finding. The ruled line that the node's own voltage may not stand on the line changes sheets 3 and 4. Peter learns it in week 11. The second node is built in week 10, to the sheets as they are.
- Peter's correction to his own papers on the store comes when he has read the answer, and not before.

The shelf.

- The thirty records that pointed at the archive now point at its mirror, in `outside/library/handbooks.toml`. With the data sheet's, thirty-one are there. Each answered with the size of the scan on hand. `outside/library/fetch` passes, 39 of 39.
- `outside/spike0` was run again: 169 checks. `outside/faults` was not run: the wiring was not touched.

### Week 10: the suitcase whole, the street closed from Thursday, the model chosen, and the second node on paper

Ruled by Christopher on 27 December 2026, with his throws for request 0007. His message ended with its closing line, and the room saw it.

- **[settled]** What was lost from the message before: the lookup for Ericsson's telex exchange stays owed, how a subscriber selects a number and what the exchange prints back. Nothing else was lost. It is in section 11.
- **[settled]** Dialled stands, from Siemens' instructions. The keyed reading rests on a search excerpt and is left out until the page is read.
- **[settled]** The Telégrafo's answer stands as fitted, with one clause added: the teleconectador belongs to the service. It is added, in both languages.
- **[settled]** The second node is built to the sheets as they are. Peter learns of the line in week 11.
- **[settled]** The lines of sections 3 and 5 under review are settled on Flores's choice: the sector machine is built to the maker's plan from the maker's book. Havana built to the same plan from a booklet, and its machine is not copied.
- **[settled]** The engineer's report from Havana is drafted outside the seal before week 14, from the library and the witnesses, each line marked. Christopher settles it line by line.
- **[proposed]** The second node. Armando's people are played by a separate session, started by way A, with only sheets 1 to 5 and order 2's list. It writes the wiring it would make and every question it had to ask. The room builds the second node's wiring from that paper alone, as a second wiring file, and runs the bench checks and the accepted program on it. Every question asked, and every check that fails, is entered as what the sheets lack. Peter answers a question only when asked, at a quarter of an hour an answer. The building is charged at the ruled rate to Armando's people, not to Peter's forty hours. Christopher asked the room to say what is wrong with it first. That is below.

The draw and the week.

- Week 10's draw, on Christopher's number: the suitcase of order 2 is whole, no part died, and the street closed the bench. Its die for more gave six. The log is `outside/draws.md`.
- The closing starts on the event's own day, Thursday 20 January 1972, by the rule of section 8. The room read the six as five working days in a row from that day: Thursday 20 and Friday 21 January, and Monday 24 to Wednesday 26 January. The rule's words are "6 closes the week", and they were written for a closing that starts on a Monday. The reading is the room's and is not ruled. It is in section 13.
- On that reading week 10 had twenty-four hours, Monday to Wednesday, and week 11 opens on Thursday 27 January with sixteen. Nothing done in week 10 depends on how far the closing runs into week 11.
- Order 2 is paid: $2,482.80. Phase 0 has 59.57 left, with 25.00 committed for FOCAL's listing.
- Peter charged 5 hours 29 minutes: 2 hours 14 minutes to burn 494 bytes into two PROMs, and 3 hours 15 minutes for thirteen answers.
- Peter learnt of CORFO's telex on the Thursday, from the paper, and Flores confirmed it. His ledger has it.
- Request 0008, for week 11, is pushed and waits for a number. Week 11 is not marked.

The second node: the sitting.

- `outside/sit --papers <the brief> <a folder for the record> <a paper> ...` is way A for a sitter with papers and no machine. Four checks were written first and failed for want of it. The session has no tool at all. Its one message is the brief and then each paper, whole, under its name. The record lists the papers by name and hash.
- The sitting was made once, on 27 December 2026, with the session's own default model. The record is `outside/sittings/week-10-hands-1`: the brief, what the session was given, and its paper. It was given the brief, the five sheets and order 2's list, word for word, and beside them only the client's own lines: its billing header, one line naming the client, a note that carries the user's address, and a note of the empty folder it ran in. No word of the project stood outside the message. It used no tool.
- Its paper is 172 nets and 826 points, thirteen questions, thirty-three lines it decided for itself, and a count of the parts against the list.
- Verified by counting, with a script of the room's that is not kept: no point stands on two nets, every pin of the twenty-four packages stands on a net or on a line of open pins, and every transistor has three leads.
- Finding. On every fact the room's wiring can say, the paper agrees with the sheets: the crystal and the divide by eight, which socket each line of U12 picks, which chips hang on CM-RAM0 and CM-RAM1, where each P0 is tied, O0 of U17 to the key, TEST from Q15, and the two poles of S2. The room read these nets and no others.

What the questions and the count show. Each is entered as what the sheets lack.

- Sheet 1 draws seven capacitors of 100 pF, C2 to C8, and its parts line counts five. Both orders were written from the count. Order 1 brought six and order 2 five.
- Finding. So Peter's own node cannot have been built to sheet 1 as drawn from the parts order 1 brought: seven places and six capacitors. His ledger of week 4 says nothing of it. What stands at the seventh place is on no paper. Peter has written that he must look. What he finds is a fact of the fiction that nobody has settled. It is in section 13.
- The button S1 of sheet 3 is on neither order.
- The order's switch for S2 is "two poles", and the sheet needs two ways as well.
- Sheet 3 still says that Peter has not seen the teleprinter. Which pins of her plug are the loop is in his ledger of week 3 and on no sheet.
- Sheet 4 gives no rating for a fuse, draws nothing on the mains side, and does not say whether GND is joined to the box.
- Sheet 5 says ten more discs are wanted and not where. Where the ten in Peter's node sit is on no paper.
- Sheet 1 says the clock cannot be set without the oscilloscope. There is one, on loan, at Peter's bench.
- Sheets 1 to 4 are headed "of 4". All five say "Not built".
- The builder marked thirty-three lines as decided by himself, and gave numbers of his own to forty-eight parts that the sheets do not number. Among them: which end of a trimmer its wiper is tied to, which diodes of a bridge are the positive pair, which way round a zener goes, the mains wiring, an earth for the box, the leads of every transistor, and washers under the two power transistors. None is on a sheet.
- Peter answered the thirteen in `inside/node/second-node-answers.txt`. He says eight of them were things a sheet should have told the builder, and that he owes a page after each sheet, as built.
- Not done: a second sitting with Peter's answers. No answer changes a net that the room's wiring can say.

What is wrong with the proposal. Christopher asked for this before the room did it.

- The room's wiring cannot say most of what the builder wrote. `outside/wiring/banco.cpp` holds the clock's rate, the store's map, the four RAM seats, the loop with its key and TEST, and S2. By its own heading it leaves out "the clock drivers, the bus logic, the supplies and the reset as parts", and section 3 forbids modelling the board's parts electrically. That is seven facts out of 172 nets. A second wiring file made from the builder's paper is the first one under another name, and every bench check passes on it whatever he wired wrongly among the fifteen TTL packages and the twenty-one transistors. So "every check that fails" would be entered as nothing, and would look like a clean bill.
- So the room has not made the second wiring file. It is not refused. It proves nothing as proposed, and what should stand in its place is Christopher's.
- What could test the other 165 nets without a model of the parts: the room writes the sheets out as nets in the same form, before it reads the builder's nets, and a tool compares the two. A difference is then a place where two readers of the same sheets part, or a slip of one of them. It is a comparison of two papers, not a run. It costs a day of the room's work and a new tool, and the room has now read some of the builder's nets.
- The sitter is the same model that drew the sheets. It fills a gap the way the author would and does not notice that it has. Its thirteen questions are a floor and not a count. A different model can be named in SITTER_MODEL. A person would be better, and rule 10 lets Christopher sit.
- The sitter writes a list and builds nothing. It makes no cold joint and puts no wire on the wrong pin. The sitting tests whether the sheets can be read, not whether a hand can build from them.
- "From that paper alone" cannot be kept by this room. The room wrote the first wiring from the same sheets and reads the builder's paper through it.
- A quarter of an hour an answer does not price what two of the answers set going. The fourth has the builder's board on Peter's bench for the clock to be set on the oscilloscope. The first leaves Peter owing a page as built after each sheet.
- The ruled rate is Peter's, for a man who drew what he builds. At that rate the node is 49 packages and stages and 24 hours and a half. Nothing rules how many of Armando's people build, whether the street closes their bench with Peter's, or what an hour of theirs costs. With one man and the bench closed from Thursday, the node is not finished in week 10 by half an hour, and on the room's reading of the closing it is finished on Thursday 27 January.
- The proposal does not say what Peter is told. The room has told him the thirteen questions and nothing of the paper's nets.
- The pilot's program is tried in the second node, by Flores's ruling that the accepted program stays in the first. So the trial waits on the node, and the node waits on these points.

The answer on the line, and the lookups.

- The clause is added to `inside/letter-from-the-telegrafo.txt`: "Es del servicio", "It belongs to the service".
- The lookup for Ericsson's exchange reported on 27 December 2026, stopped early at the day's end. The room has checked none of it on the page. Nothing of it has reached Peter, and the Telégrafo's answer is not changed. What follows is the lookup's.
- For Christopher, before anything rests on it. Ericsson's own site refused the lookup with 403, once, and that one request had gone out under a client name written like a browser's. The lookup then read the same issues of Ericsson Review from the Internet Archive's copy of 2016 of the firm's former history site, which Project Runeberg's index links to. Whether that is another source or a way round a refusal is Christopher's. If it is the second, every line below from Ericsson Review falls back to unread.
- Finding, by the lookup, read on the page image. Ericsson Review, volume 42, 1965, number 4, page 140, "Telex Contract with Chile": on 28 October 1965 L M Ericsson signed with the Dirección de Aprovisionamiento del Estado for "El Servicio de Correos y Telégrafos de Chile": "13 automatic terminal exchanges for altogether 660 subscribers, 2 manual exchanges and 4 trunk exchanges with a total capacity of 500 lines for automatic transiting of telex calls between the capital, Santiago, and Valparaiso, Talca and Concepción", with delivery expected in the second half of 1967. The tender of 1963 asked for three manual tables. The item names no type of exchange and no way of selecting.
- Finding, by the lookup, read on the page image. Ericsson Review, volume 45, 1968, number 1, "Signalling in L M Ericsson Telex System", is the article that refused the reader before. Page 6: the system's signalling is "CCITT Type B with keyboard selection and printed service signals". Page 12: the subscriber "sends the B subscriber's number preceeded by figure-shift (keyboard selection)", and "A printed proceed-to-select signal GA is sent". Volume 44, 1967, number 2, page 70: "Keyboard selection is the normal procedure".
- Finding, by the lookup, read on the page image. The same exchange serves a subscriber with a dial, marked line by line: volume 45, page 7, "The possibility both of keyboard and dial selection". Ericsson made four control units, for single or double current and for keyboard or dial: volume 44, page 76. So Siemens' instructions with a dial and an Ericsson exchange do not contradict each other.
- Finding, by the lookup, read on the page image. Volume 45, page 12: "In the free line condition a current of about 5 mA flows through the subscriber's loop", it "rises to about 40 mA" on a call, and "the polarity of the subscriber's line is reversed for starting of the teleprinter motor". So the line of the Telégrafo's answer on the current, invented for Chile from a German book, is also Ericsson's own, of 1968. It is still not Chile's.
- Finding, by the lookup, read on the page image. What the exchange prints back: the time in hours and minutes and then the called machine's answer-back, and the codes OCC, NC, NA, ABS, DER and NP, each after the time. Volume 45, pages 7, 8 and 12.
- Finding, by the lookup, read on the page image. The Siemens T100 on Ericsson exchanges with keyboard selection is attested for Australia: volume 45, pages 25 and 30.
- Finding, by the lookup. The terminal exchange is the ARB 111, a crossbar exchange of 40 to 400 lines, under ARM transit exchanges. Volume 44, page 66, in the text of the scan.
- Not found: which exchange Chile had, how a Chilean subscriber selected, what was printed back in Chile, and any Chilean figure for the loop. Not found: the volts on a single-current loop.
- Left unread when the lookup was stopped: Ericsson Review of 1962, 1973 and 1974, the White Book's Recommendation U.1, and the rest of the article on Spain's network in volume 47. A Spanish patent for a "teleconector" and Ericsson's Spanish house paper of 1968 were seen in search excerpts only.
- So Christopher's ruling that dialled stands until the page is read now meets the page, as a lookup read it: the exchange's normal way was the keyboard, a dial was possible, and nothing says which Chile had. Whether the answer changes before week 11 is Christopher's. It is in section 13.
- The lookup's files are under the session's scratch folder and are not kept.
- A lookup read the twelve logic sheets of the 8/S for Peter's count, D-BS-8S-0-9 to -20, at the scan's own 400 dots to the inch. It reported after week 10 was closed, so the count is Peter's paper in week 11. The room has checked none of it on the page. What follows is the lookup's.
- Finding, by the lookup. Every sheet is legible, and it says it read every symbol. Over the twelve sheets: 90 flip-flops, 153 inverters, 125 gates of two inputs, 24 of three, 13 of four, one of five, seven of six and one of nine. 46 of the 61 gates of the wider card are widened through diode cards, by 88 inputs in all. 27 wired nodes join 96 gate outputs. 48 pulse amplifiers, two clocks at 1.33 and 2 megacycles, four delays, one decoder of three bits to eight, and 68 lamp drivers.
- Finding, by the lookup. By sheet, as flip-flops, inverters and gates: Memory Buffer 16, 48, 15. Link and Skip Control 1, 1, 12. Bit Timing 7, 5, 6. Memory Address 13, 7, 9. Word Timing 8, 30, 36. Adder 2, 4, 18. Control 5, 4, 9. Instruction Register 4, 21, 25. In-Out 3, 13, 20. Memory Control for 4K 6, 2, 7. Program Counter 12, 1, 4. Accumulator 13, 17, 10.
- Finding, by the lookup. The count closes against the slot chart for 4K: the sheets use every circuit of the 21 inverter cards, the 21 cards of two-input gates, the 20 wider gate cards and 8 diode cards. It confirms the earlier count of the twelve card types, 160 cards, with 37 more in the memory, the loads and the connectors.
- Finding, by the lookup. The printed sheets are of mixed revision. Sheets 9, 13, 15 and 17 carry hand-lettered additions in slots that exist only on the chart for 8K, and sheet 18 agrees with the chart for 4K against them. A strict 4K machine has 147 inverters, 105 two-input gates and 60 wider ones. Two gates are drawn on two sheets each.
- Finding, by the lookup. The logic is negative-true: page 3-2, "a logic level is regarded as true when negative (-3 Vdc) and false when ground". Flip-flops, delays and pulse amplifiers take a level and a pulse together through a diode-capacitor-diode gate, page 3-5. Pulse amplifiers and clocks give pulses of 100 nanoseconds. This decides how the logic goes into TTL, and that is Peter's.
- Finding, by the lookup. The teleprinter control is two cards of integrated circuits and is drawn as blocks. The receiver card W706 has 21 packages by its own notes. The lookup put the transmitter card W707 at 19, read at reduced size.
- Not read by the lookup: the logic sheet for 8K, the right-hand column of the teleprinter sheet, the inside of the two teleprinter cards, and whether one inverter on sheet 17 is a fourth driver of IOP2.
- The lookup's crops are under the session's scratch folder and are not kept.
- The price of FOCAL's listing was not found, on a document of the library or in the maker's index of July 1972. Peter has 25.00 committed. When the listing comes its price will be an invented one unless a source is found. It is in section 13.
- `outside/spike0` was run again: 173 checks. `outside/faults` was not run: the wiring was not touched.

### Week 11: the closing ruled, the second builder's paper, the lookups' rule, and the Telégrafo's answer changed

Ruled by Christopher on 28 December 2026, with his throws for request 0008. His message came in two parts and both were seen whole. The room stopped before Peter's week 11, at a decision that is Christopher's: it is the last entry of this section.

The draw and the calendar.

- The draw was made once, on Christopher's number 222324. No part died: 19 of 100. The street's own die left the week open: 5 of 20. The log was committed and pushed alone.
- **[settled]** The room's reading of week 10's closing stands, and its words are in section 8. The street closed the bench and the desk from Thursday 20 to Wednesday 26 January. Week 11 opens on Thursday 27 January with sixteen hours.
- **[settled]** Flores confirms CORFO's telex to Peter on Thursday 27 January, when the desk opens. The Telégrafo's answer is read that day.

The second node. Christopher's rulings on the proposal of week 10.

- **[settled]** The second wiring file is not made. The room's second node is the first under another name, and the room cannot test a hand. Section 12.
- **[settled]** In its place a second sitter is started by `outside/sit --papers`, on another model, with the same brief, sheets and list. The room writes no nets. A tool compares the two papers net by net. Each difference is entered as a place where the sheets can be read two ways.
- **[settled]** One of Armando's men builds it, at one and a half times Peter's building rate. The street closes his bench as it closes Peter's. The words are in section 8.
- **[settled]** An answer from Peter is charged at the time it takes. The words are in section 8.
- **[settled]** Peter was rightly told the questions and none of the nets. He is told the differences as questions too.
- **[settled]** The seventh capacitor and the ten discs are Peter's to read off his own node. It rests on his word, under the departure that the board is taken as given.
- **[settled]** FOCAL's listing is booked at $25 until a price is found.
- Flores, on the same day. Peter writes a page as built after each sheet, in week 11. Armando's rule is met by those pages and not by the sheets. The count of capacitors on sheet 1 is corrected by a note. Flores has written to Havana, and the answer is that Santiago's man may copy the memory's circuits by hand, the drivers and the amplifier, and carry his notebook home. The drawings of the machine's logic stay at the centre. He leaves in week 11 and is back at the start of week 14. The answer is invented: section 12.

A mistake of the room's about the first builder.

- Finding. The room wrote in week 10 that the first builder "is the same model that drew the sheets", and put it to Christopher as a fault in his proposal. It was wrong. The room had not read its own record. `outside/sittings/week-10-hands-1/given.txt` has the session's own line: Opus 5.6, the client's default when no model is named. The sheets were drawn by Fable 5.2, by the lines the commits of the sheets carry.
- So the first builder was already another model than the author's. Christopher ruled for "another model" on what the room had told him. The room named Sonnet 5.6 for the second, which is other than both. Whether that is what he wants is his to say.
- The lines of week 10 and the row in section 12 stand as written, with this correction after them. Two models that did not draw the sheets have now read them. Neither is a hand at a bench.

The second sitting.

- It was made once, on 28 December 2026, with `SITTER_MODEL=claude-sonnet-5-6`. The record is `outside/sittings/week-11-hands-2`. The brief is the first builder's, byte for byte. The six papers are the same by their hashes. Sheet 1 had not yet had its note.
- Verified from the read-back. One request. Words of the project outside the brief: none. Tools used: none. Beside the brief and the papers it was given what the first was given: the client's billing header, one line naming the client, a reminder that carries the user's address, struck out in the record, and a note of the empty folder.
- Its paper has 170 nets, 773 points on them and 49 leads left open. It marked 53 lines as its own, against the first builder's 25.
- It asked thirteen questions, as the first did. Eleven are the first builder's. Two are new: what values R5, R6 and R7 ended at and whether the trimmers reach the three widths, and whether a node with another kind of 4002 needs a listing of its own. The first builder asked two that the second did not: S2's tags, and the transformers. So the two readers asked fifteen things between them.
- Both count the same shortage: two 100 pF capacitors, ten discs and one push button.

The tool, `outside/nets`.

- Verified. It reads the first part of each paper: a name, a colon, the points. A net is known by its points and never by its name. Two builders agree on a net when each has one net there and the two hold the same points. A place where they do not is printed once, with the nets of both that meet in it.
- Verified. The sheets are given to it for the numbers of their parts and for nothing else. A part numbered with a Z that stands on no sheet is the builder's own, and is never matched with the other builder's. Both builders began their own parts at Z101, and without this the tool printed fifteen places, most of them a collision of numbers.
- 23 checks, on papers the room made up. They were seen to fail first: there was no code. Two more were added and seen to fail when the first run on the real papers showed a rail named `-10` read as `10`, and the collision of numbers.
- Finding. The room's count of the first paper in week 10 was 172 nets and 33 lines marked. The tool counts 171 nets, two lines of open leads and 25 nets marked. The points agree at 826. The counter of week 10 was not kept, so the room cannot say where it differed.

Where the two papers differ. Eleven places.

- Finding. Five are the three bridges of sheet 4. The sheet names four diodes for each bridge, "CR10 to CR13", "CR14 to CR17", "CR19 to CR22", and does not say which arm each stands in. Both builders made a bridge each time. They put different numbers in the arms. The sheet can be read two ways here, and either works: the four diodes are alike.
- Finding. Three are S2. The sheet gives its contacts no names. Each builder named them and said how. Read by their own keys the two agree: the pair that moves to the loop, one throw to the teleprinter, the other to the line. The first builder asked about S2's tags, and Peter answered on 18 January.
- Finding. One is the crystal. The room's brief gave no first end for a crystal. Both wired it between the same two points. It is the brief's and not the sheets'.
- Finding. Two are the command lines to the RAM. The first builder joined pin 16 of U16 to pin 11 of U17 and U18, and pin 15 to pin 11 of U19 and U20. The second wrote none of those six points, on a net or as open. Sheet 5 says both joins plainly, at U16 and again at each 4002. So this is one reader's slip and not two readings. A node wired so never finds its RAM.
- Not compared by the tool: each builder's own parts. The room read them. Both put a disc at each of U1 to U16 and one at CR18. At CR18 the first went from the PROMs' supply to +5 and the second to ground. Sheet 5 says only "at CR18". The second asked, and Peter had answered the first on 18 January: to +5. That is a twelfth place, and a real one.
- So of what the tool found, the sheets can be read two ways at the bridges, harmlessly. S2 and the disc at CR18 were already questions. The crystal is the room's. The command lines are a slip.
- What goes to Peter as questions, in week 11: which diode stands in which arm of each bridge; whether the crystal has a first end; and whether the command lines of sheet 5 are wired as written, since one reader left them out. With the two new questions of the second builder that is five.
- What this does not show. Neither sitter built anything. A slip in a list of nets is not a slip of the iron, and a paper with no slip is not a node that works. The room cannot test a hand.

When the second node is finished.

- A node is 49 packages and stages. At three quarters of an hour each that is 36¾ hours. Armando's man began on Monday 17 January. Week 10 gave him three days, 24 hours. The street closed his bench from Thursday 20 to Wednesday 26. He finishes on Friday 28 January, in week 11, 4¾ hours into the day.
- That holds only if he lost no hour waiting for an answer or for a part found in Santiago. Nothing ruled says he does.
- Its clock is then set on Peter's bench with Peter's oscilloscope, by Peter's answer of 18 January. That is Peter's time, at the trial rate. The pilot's program is tried in it after that.

The lookups' rule.

- **[settled]** A lookup names itself honestly. A request that is refused under an honest name is recorded as refused, and is not sent again under another name. Ruled by Christopher on 28 December 2026.
- A lapse. On 27 December 2026 the lookup for Ericsson's exchange sent one request to ericsson.com under the name "Mozilla/5.0 (compatible; research-reader)". It was refused with 403. The room's brief had not said what name to give. Every later request of that lookup went under "research-reader/1.0". Nothing was read from ericsson.com. The request is recorded here as refused.
- Verified. `outside/library/fetch` now asks under one name, `library-fetch/1 (automated; curl)`. The name carries nothing of the project or of anyone in it. A host's answer of 401, 403, 429 or 451 is printed as a refusal, with the answer and the name given, and written into `outside/library/refusals.md`. The request is not sent again. 10 checks, against a server of the room's own on this machine that writes down every request. They were seen to fail first. No refusal has been written yet: all 39 scans were already on the shelf, so the tool asked nobody.
- `outside/library/lookups.md` holds the words that open every lookup's brief from now on. A line in CLAUDE.md points to it.
- **[settled]** The Internet Archive's copy is another source, a library's own copy, and stands. It is cited as the Archive's, with the date of its capture. Nothing fetched from it is committed. Ruled by Christopher on the same day.

The mirror of the shelf, which Christopher asked about.

- What name the tool gave. On 27 December 2026 `outside/library/fetch` set no name, so curl gave its own: `curl/` and its version, which is 8.18.0 on this machine today. The room did not write the name down at the time. Under that name the archive at bitsavers.org answered 403 for two scans.
- The tool then asked bitsavers.trailing-edge.com under the same name and was answered. No name was changed and no second tool was used. In that it is not the lapse.
- In the other half it is the same kind of case as the Archive's copy: a first host refused, and the same scans were taken from another holder. The room believes the archive itself names this mirror, and has not read a page that says so. The room did not ask the archive again and does not know why it refused.
- So by the ruling on the Archive's copy the mirror stands, if the archive does name it. If it does not, the thirty records rest on a copy whose holder the room cannot name. That is Christopher's to weigh.

Ericsson Review, read by the room.

- The room fetched three issues from the Internet Archive's captures of 25 March 2016 of ericssonhistory.com, under the name "research-reader/1.0 (automated; curl)". All three answered 200. The files are in the session's scratch folder and are not kept.
- Verified, read by the room on the page image. Volume 45, 1968, number 1, "Signalling in L M Ericsson Telex System". Page 6: the signalling "may be characterised as CCITT Type B with keyboard selection and printed service signals". Page 7: the proceed-to-select signal is "a teleprinter signal GA (go ahead), as the subscriber's attention is directed to the teleprinter after the motor has started, not to the control unit". Page 7: "The possibility both of keyboard and dial selection was achieved through the fact that the register can be equipped with a special decadic receiver and through the use of classification". Page 7: the codes OCC, NC, NA, ABS, DER and NP, each after the time.
- Verified, the same way. Page 12: "In the free line condition a current of about 5 mA flows through the subscriber's loop. On initiation of a call (depression of a button on subscriber's control unit which reduces the impedance on the subscriber's loop) the current rises to about 40 mA." Then the exchange is through-connected in about 400 ms, and "at the same time the polarity of the subscriber's line is reversed for starting of the teleprinter motor. A printed proceed-to-select signal GA is sent". Then: "The subscriber then sends the B subscriber's number preceeded by figure-shift (keyboard selection). A call-connected signal from the B subscriber is received in the form of his answer-back preceded by a time signal indicating hours and minutes." On an incoming call "the polarity of the subscriber's line is reversed and the current is raised to 40 mA".
- Verified, the same way. Volume 44, 1967, number 2. Page 70: "Keyboard selection is the normal procedure". Page 76: the control units "are made in four types", for single or double current and for keyboard or dial selection. Its figure 11 shows two units, each with keys, one with a dial. The text does not name the keys.
- Verified, the same way. Volume 42, 1965, number 4, "Telex Contract with Chile": signed on 28 October with the Dirección de Aprovisionamiento del Estado, for "El Servicio de Correos y Telégrafos de Chile": "13 automatic terminal exchanges for altogether 660 subscribers, 2 manual exchanges and 4 trunk exchanges with a total capacity of 500 lines". The page number, 140, was read in the scan's text. It names no type of exchange and no way of selecting.
- So the page bears the keyboard out for the maker. Nothing read says which way Chile's subscribers selected.

The Telégrafo's answer, changed before Peter reads it.

- **[settled]** On these exchanges the subscriber presses the calling key, the exchange prints GA, and the number is typed on the keyboard. The teleconectador has a calling key and a clearing key. A dial is fitted on some lines only. Found for the exchange's maker, inferred for Chile: section 12. Ruled by Christopher on 28 December 2026, if the room's reading of the page bore it out. It did.
- `inside/letter-from-the-telegrafo.txt` is changed in its second and fourth heads, in both languages, and in nothing else of the letter. The lamp of the calling key went with the dial, since the ruled line has no lamp. Its heading now says it is dated Monday 24 January and was read on Thursday 27, when the desk opened.
- The draft outside the seal is not changed. A note at its head says where the answer now departs from it.

What the page does not bear out. This is where the room stopped.

- Finding. The room wrote on 27 December that the answer's line on the current "is also Ericsson's own". That was too much, and Christopher ruled on it. Five milliamperes at rest and forty in a call are the maker's. The reversal is not where the answer has it.
- The answer says: "When the far end answers, the exchange turns the current round." That is the German network's way, from the book the line was first drawn from. The maker's page has the polarity reversed as soon as the exchange is through, about four tenths of a second after the key, to start the caller's own motor, and before GA is printed. What tells the caller that the far end has answered is printed: the time, and then the called machine's answer-back.
- It matters to Peter's page. How the node knows that a call is through decides what stands on sheet 3 and what the program must read. By the answer as it stands, a reversal tells it. By the maker's page, only characters do.
- The answer also keeps two sentences from Siemens' instructions: the lamp in the clearing key lights when the connection is made, and the clearing key ends the call. Nothing on the maker's pages read has a lamp, and none names a clearing key on the control unit. The lookup's line that the Siemens machine in Australia "itself incorporates calling and clearing keys" was read in the scan's text only, on page 30, and puts the keys on the machine.
- And the answer says a break of one or two seconds clears the call. The maker's page 10, in the scan's text only, has the exchange take a clearing in 400 to 600 ms.
- None of these sentences was changed. Christopher ruled on the dial and the keys, and not on these. Whether they change before Peter reads the answer is his. It is in section 13. Peter's week 11 is not begun.

Ruled by Christopher later on 28 December 2026, on the room's stop. His message was seen whole. Nothing had followed item 28 of the one before.

- **[settled]** One maker throughout. The answer has the reversal as the maker has it: the exchange turns the current round about 0.4 seconds after the calling key, which starts the caller's motor, and then prints GA. A call that is through is told in print: the time, and then the called machine's answer-back.
- **[settled]** The answer gives what is printed when a call fails, as the maker has it: OCC, NC, NA, ABS, DER or NP, each after the time, with the page's meaning for each.
- **[settled]** The sentence about the lamp in the clearing key is struck. The answer has no lamp now.
- **[settled]** Each of these is found for the maker and inferred for Chile: section 12. The engineer's invitation to bring a meter to the Santiago exchange stays.
- Verified, read by the room on the page image. Volume 45, page 10: "The breaking of the subscriber's loop, which indicates clearing, is allowed to last for max. 150 ms, after which the idle circuit condition is restored. After the recognition time for the clearing signal, 400–600 ms, the polarity of the subscriber's line is reversed and the current returns to the free line value."
- So the page gives 400 to 600 ms, as the time the exchange takes to know a clearing. The answer now says: "A break in the line of 400 to 600 milliseconds is, to the exchange, the end of the call." The page does not say how long the clearing key itself holds the loop open.
- The same paragraph says more, and the answer does not have it. It is about the line of the party who did not clear. There the exchange breaks the loop for at most 150 ms, and after the 400 to 600 ms it turns the polarity back and the current falls to the free value. Christopher has not ruled on it. It is in section 13.
- One sentence the room put in beyond the words of the ruling, from page 12: "The exchange prints the time on both machines." The page has, of an incoming call: "The B subscriber receives a time signal, after which his answer-back is tripped." Flores asks Peter what the node hears when a call arrives, and this is part of it. If Christopher strikes it, Peter's page changes. It is in section 13.
- `inside/letter-from-the-telegrafo.txt` is changed in its third and fourth heads, in both languages. Peter reads it on Thursday 27 January.
- **[settled]** Sonnet 5.6 stands as the second builder. Neither builder drew the sheets.
- **[settled]** The two missing RAM lines are the builder's slip and not the sheets'. The bridges of sheet 4 are a place the sheets can be read two ways, harmless as they stand. Peter names the diodes' arms on his page as built.
- **[settled]** The mirror stands as another holder's copy, on the Archive's footing.
- The page on which the first archive names it. The room asked bitsavers.org for its front page once, under "research-reader/1.0 (automated; curl)". It was refused, 403. That is recorded here as refused, and it was not asked again. The Internet Archive's newest capture of that page, of 20 December 2026, is itself a 403: the archive had refused the Archive's reader too.
- Verified, read by the room in the text of the Internet Archive's capture of 2 January 2025 of www.bitsavers.org. Under "Active Mirrors", "Web": "bitsavers.computerhistory.org bitsavers.informatik.uni-stuttgart.de bitsavers.trailing-edge.com". And: "It was designed to be cloned as-is to be an exact copy of bitsavers.org". So the first archive names the mirror, as of January 2025. The room has not read the page as it stands today.
- The README names `outside/nets` in one line.

Week 11, Thursday 27 January, on Peter's desk. The room stopped when his page on the line was written, as Christopher asked.

- Nothing ran. No tool of the room's was used for him. He is charged an hour and a quarter, for five answers at a quarter each. Charged to date: 235 h 08.
- His papers: `inside/node/second-node-answers-2.txt`, a note at the foot of `inside/node/sheet-1-clock.txt`, `inside/line.txt`, and the ledger opened for the week.
- On his word, under the departure of section 12: C8 of his node is a ceramic disc of 100 pF found in Santiago in week 4, and the ten added discs stand where he told the builder on 18 January.
- He put off two readings to the pages as built: where the three trimmers stand, and which diode is in which arm of each bridge.
- Finding. His page says the pilot's program needs no byte for the line. It rests on his reading of his own listing, which has not run: the first character of the time is taken for an item and the second kills the line. Nothing has tried it.
- Finding. His page is longer than the one page Flores asked for, and says so.
- Not begun: the pages as built, the count of the twelve sheets, the gate page, and the trial of the pilot's program in the second node. Week 11 is open, with fourteen and three quarter hours left of sixteen.

### Week 11 closed: the turn of the game, the second node tried, and the room's work on the question

The turn. Christopher's message of 28 December 2026 was seen whole.

- **[settled]** Eleven weeks have gone on one worker at one machine. That work stands. It has not touched the question the project was founded on: whether cheap machines can see and then balance an economy. From here the weight goes on that question. Christopher's words, of 28 December 2026.
- **[settled]** From Monday 7 February 1972 the four mills joined to CORFO send their six items each day by teleprinter, by hand, in the pilot's form, from a card. A clerk of the textile committee makes the sheet. No node is needed for it. Emilia writes the card, and Peter checks that its form is the form his program takes. Ruled by Flores on the same day.
- **[settled]** Flores means to take the phase 0 gate at the end of week 14, Sunday 20 February 1972.
- **[settled]** The line. The four mills on their lines to CORFO first, with no byte changed. The Telégrafo's own relay if it gives one, two reed relays if not. The node is not floated on the pair. No word from the caller and no third PROM: the Telégrafo is asked whether a plant's line can be closed to every caller but one. Peter goes to the Santiago exchange with the meter in week 12, a teleconectador is on his bench that week, and sheet 3 waits for the visit.
- **[settled]** "The exchange prints the time on both machines" stands in the Telégrafo's answer. The 4002s of order 2 are all 4002-1. The mirror stands. Ruled by Christopher on the same day.

Week 11, Friday 28 January, on Peter's desk and bench.

- Armando's man finished on Friday, as the room had reckoned, and brought the node to Peter's bench. That he finished, that his four 4002s are marked 4002-1, and that its clock was set in two sittings at the oscilloscope rest on Christopher's ruling and on Peter's word. The room has one model of the node and no model of a hand or a clock driver: section 12.
- Verified. The pilot's program, `inside/node/informe-2.lst`, 494 bytes, ran for the first time anywhere, by `outside/trial 11`. The rule held: he had built his node and burned those PROMs in week 10, and the second node is the first under another name.
- Verified, trial 1. Switched on, it gave the turn. `0 41728+?` was answered `0 41728 . 1`. `1 340+?` was answered `1 340 . 2`. `+?` alone printed both lines. The full stop prints on her machine as the figure of M: the harness shows it as unknown.
- Verified, trial 2. With that report held, the room struck what a call would bring by the Telégrafo's letter: `09.11`, the figure of D, then a line `40417 yarur cl`. Nothing was answered. After the two line keys, `+?` printed the report as it was.
- Verified, trial 3. An answer-back `tome 4 17` and then `+?` with no line key: no answer, and no answer to a second `+?`. A second answer-back `tome 417+` and `+?`: no answer. After the two line keys the report was as it was.
- Verified. `outside/second 11` on trial 1's keys: the second emulator printed the same page as the first, key for key. Trials 2 and 3 were not run on the second emulator.
- So Peter's claim of Thursday held for every case struck. He had one thing wrong on the safe side: letters before the figures on a line kill it, so an answer-back with letters in it is never a turn.
- Not tried, and he says so: an answer-back of figures alone after its own line keys, followed by a sector that forgets its line keys. By his listing it is taken as a turn. It is first on Monday of week 12.
- Not tried: items 2 to 7, a new day, the mains off and on, the hand switch, and anything on a line.
- He is charged three hours on Friday: an hour and a half for the clock, and half an hour for each trial. Week 11 is closed at 4 h 15 of 16. Charged to date: 238 h 08. No dollar moved.
- His papers of Friday: `inside/node/trials-week-11.txt`, a page AS BUILT at the foot of each of sheets 1 to 5, `inside/minister-week-11.txt`, and the ledger closed.
- Finding. The pages as built give no figure for where the three trimmers of the clock stand. Peter had told the builder he would measure them. Nothing in the room holds such a figure, and the room would not invent one in his hand. His page says why a copied figure would be wrong for another board. If Christopher wants a figure, it is an invented one and goes in section 12.
- Finding. To Flores's question, what the node gives that a teleprinter and a card do not, Peter answered: for four mills, little. His four things are the form refused at the keyboard, the day held, the count of keyings, and the receipt.
- Finding. He told Flores what cannot be true at the end of week 14: no node at a mill, nothing of his on a line of the Telégrafo's, no sector machine, no sum done by any machine, no norm held at a plant, no report kept through a mains failure. The gate can judge the node and the form. It cannot judge the line, the sector or the plan.

What Peter and the exchange are to be told. `outside/letters/exchange-visit-draft.md`.

- The room drafted what Peter measures and is told at the Santiago exchange in week 12, each line marked. Five lines are found for the maker. For eight nothing is found, and choices are offered with what each does to his work.
- Finding. Three of his unknowns are one choice: whether the teleconectador has a local key. If it has, the node's place is between the unit and her machine and not on the Telégrafo's pair, and sheet 4 loses its 150 volts.
- Whether the box is passed is a person's choice and has no source. It is Christopher's alone.

Spike 6, the smallest version. `outside/harness/mills.py`, `outside/mills`, `outside/economy/`.

- Built on 28 December 2026, failing checks first. Four mills send six items a working day in the pilot's form. Behind each sending is a truth. A mill may shade its cloth, forget an item, send a day late or send nothing, and its hand may slip in four ways.
- Three things are kept apart: the truth, the sending, and the account that sets one beside the other. A sending carries the day it is about and the day it came. The account is read at a gate and at no other time.
- Verified. Thirty checks. The same seed and day give the same paper. What a mill does to its paper moves no figure of the truth. The command that prints the paper prints nothing of what is behind it.
- Finding. The truth has no memory: no stock is carried and no recipe ties yarn to cloth. No arithmetic on the sendings can catch a shaded figure. That waits for the March exam to be settled.
- The design is `outside/economy/design.md`, for Christopher to settle: who holds the seed, who makes the sheet, whether the line die falls on the four lines, the ranges, the mill's week and the plants' numbers.

The two exams. `outside/exams/`.

- Drafted on 28 December 2026 for Christopher to settle. October 1972 examines seeing under the strike, with nine pass marks. March 1973 examines one balance of cloth, with ten. Each pass mark is a count.
- A lookup read the sources in machine text. The room has checked none of its lines on a page image. Each line is marked as a period paper, a later one, or the room's own.
- Finding, by the lookup. No paper read says that telex, telegraph or telephone service was cut anywhere in October 1972. Two ENTEL towers near San Carlos were mined on 24 October and stood. Section 6 has "half the lines down". The exam offers both, and Christopher takes one.
- Finding, by the lookup. The mills ran through the strike. What the record shows a minister deciding is where requisitioned trucks go, which mill has stopped, and where cloth goes when its buyers have closed.
- Finding. The pilot's six items carry what was taken in. They carry no stock and nothing of cloth sent out. Two of the three decisions cannot be made from them as they stand.
- Finding, by the lookup. A mill's plan for 1973 was printed for Sumar: tonnes of each fibre in, with dollars for what is imported, metres of cloth out, and where it goes. One mill's output is another's input. No national output in metres, no material balance and no table of inputs for textiles was found.
- Finding. The record's own trouble with cloth in March 1973 is where it went after it was made. Distribution is out of scope at every phase. The March exam keeps to that and says so against itself.
- Not read: Beer's Brain of the Firm and Platform for Change, and Winn's Weavers of Revolution. The Internet Archive refused the search inside two of them.

A rehearsal of one balance in FOCAL. `outside/harness/balance.py`, `outside/balance`.

- A rehearsal of the room's own, on Christopher's word. Nothing in it is Peter's and nothing run in it exists in the fiction.
- The round. The sector holds a target for cloth and a supply of yarn. It offers each of twenty mills a quota. Each mill answers on the line with two figures: the cloth it takes, which its capacity bounds, and the yarn that needs by its own norm. What was not placed is offered again in equal parts, until it is under a hundredth of the target, or no mill takes more, or the yarn does not reach. The sector holds no mill's capacity and no mill's norm.
- The program is thirteen lines of FOCAL, 427 characters. The mills are the room's and the room types their answers.
- Verified. FOCAL, from the maker's tape, offered each mill in each round what the room's own working said, to the metre, and ended on the same word after the same rounds. Nine checks.
- Memory. With the program and its thirty variables in, FOCAL takes 72 variables more before it answers ?06.54. A variable is five words. So 360 words are left, and a mill costs one variable. If the sector also held each mill's capacity and norm, a mill would cost three, and about thirty mills would fill it for one good.
- Time. One round over twenty mills is about 60 seconds of the serial machine by the maker's times, with the stand-in's waiting between keys taken out: three seconds a mill. That is 1.6 million instructions, most of them FOCAL reading and printing figures.
- The line. 31.6 characters pass for a mill in a round, both ways. At 50 baud that is under five seconds. Twenty mills are a minute and a half of line in a round.
- Rounds to settle, to a hundredth of the target: 2 at half the mills' capacity, 4 at 80 in a hundred, 8 at 95, 11 at 99. Each round is a fresh exchange with every mill.
- The arithmetic. FOCAL holds whole numbers exactly to at least 8,388,608 and not to 16,777,216. It prints six figures: 123456.78 prints as 123457.00, and 1234567 as 0.123457E+07. A day's cloth for twenty mills fits. A month's for the sector does not print exactly in metres.
- Finding. What refuses first is the line, and not by its characters. The sector machine has one teleprinter port, and a round is twenty exchanges. On the switched network that is twenty calls a round and 80 to 220 calls to settle. On the four lines to CORFO it is four machines and a person between them and the sector machine. Memory refuses second, when the sector is made to hold what the mills know. The time refuses third: eleven rounds are eleven minutes of the machine. The arithmetic refuses last.
- Finding. That memory lasts only while the mills hold their own norms is section 1's settled claim, and here it has a number.
- Finding. A line of more than 72 characters is refused by FOCAL with ?10.:5, and the rest of it is obeyed as a new line. The room met it in its own check.
- Not measured: a second good, a mill that changes its answer between rounds, and anything on a real line.

Three rules for phase 1. `outside/phase-1-rules-draft.md`. Drafted, with what is wrong with each. None is settled.

A reed relay, priced. A lookup of 28 December 2026.

- Verified by the lookup on the page image, not repeated by the room. Allied Electronics' Industrial Catalog 710 for 1971, in the copy at alliedcatalogs.com. Its cover has "After Jan. 15, 1971", so it was printed before that day. It is on the library shelf by its date.
- To key a loop: Magnecraft 101MPCX1, a dry reed with a 6 volt coil of 70 ohms, "10 VA max at ½ A or 200 VDC max", marked "non-inductive", 1 ms to close and 0.5 to open, 5 million operations: $3.60 each for 1 to 24. Page 241.
- To feel the current: Magnecraft W102MX-1, a coil of 100 ohms rated at 40 mA: $2.40 each for 1 to 9. Page 239. No current at which it must not close is printed. That it stays open at 5 mA is inferred.
- Finding, by the lookup. No dry reed in the catalogue is rated for an inductive load, and her printer's magnet is one. The catalogue's own remedy is a selenium protector at $1.35. Five million operations are about 55 hours of steady keying at 50 baud. A mercury-wetted reed, Magnecraft 132MPCX2, is $6.41, has 25 million, and must stand upright.
- Finding, by the lookup. The same catalogue has a polar telegraph relay to buy: Sigma 72AOZ-160-TG, "telegraphy to 500 pulses/sec", contacts "rated .06 A, ind. load", $37.40. It is the only relay found with an inductive rating at telegraph current.
- The catalogue's prices "apply only to the United States, Puerto Rico and Canada", with a least bill of $10.00. So they are a suitcase's prices.
- A lapse to enter. The lookup asked bitsavers.org for its robots file and was refused, 403, under the honest name. It fetched nothing from that host or its mirrors.

The requests for weeks 12 to 15, and what is wrong with a turn of four weeks.

- Requests 0009 to 0012 were pushed together in one commit. Each names the part in two nodes and the street.
- Wrong, first. The gate falls inside the turn. If Flores takes it at the end of week 14, week 15's odds are the next phase's, which the room does not hold, and a feast for the gate and the purse are due at once. By the rule those dice go to the next batch, which begins at week 16. So week 15 would open with no draw that can be made. Request 0012 is written at the odds of phase 0 and says it is void if the gate is taken.
- Wrong, second. The die for which package depends on what is seated when the week opens, and that is not known three weeks ahead. If a part dies in a node whose packages have changed, Peter would know that a part is dead and not which for up to three weeks. The requests list the packages as they are today and say the die is void if they differ.
- Wrong, third. Four numbers are in the room's hand for up to three weeks before their weeks. A roll is a sum the room could do on any day. Nothing but the room's word keeps it from doing so, as before, but for three weeks and not for a night.
- Wrong, fourth. The four requests share one commit, so two requests given the same number would roll alike die for die. The four numbers must differ.
- Wrong, fifth. An order approved inside the turn needs a suitcase draw, and that is a stop for a number. With relays to buy, one is likely.
- Not wrong: a street closing in an ordinary week begins on Monday and cannot run into the next.

What ran in the room on 28 December 2026, and what did not.

- Verified. `outside/spike0`: 245 checks, all passed, with the mills' thirty and the rehearsal's nine among them.
- Not run: `outside/faults` and `outside/thirty`. The wiring was not touched.
- Still running when this was written: the lookup for the calendar of February to September 1972. It came back afterwards, and is entered below.

The calendar for February to September 1972. `outside/calendar-1972.md`, with the lookup's report whole beside it.

- Built on 28 December 2026 from La Nación, weeks 12 to 46. The room read none of the paper for it: a lookup read 243 issues in machine text and about 85 page images, under the honest name, with no refusal. Every row is a lookup's finding and none is verified by the room.
- Finding. Four feasts on the calendar close a bench day in the window, on five days: Good Friday 31 March, 1 May, 15 August, and 18 and 19 September. Good Friday rests on an advertiser's notice. Thursday 29 June was a working day in 1972.
- Finding. By the settled words, twenty-six of the thirty-five weeks are marked, and all but four from April to September. The marking no longer tells one week from another. The odds for phase 1 are Christopher's.
- Corrected. Week 15 is marked, on a gathering before the Senate on Tuesday 22 February that the first calendar had not found. Week 17 is marked, on the building workers' march of Wednesday 8 March. The line in section 8 that lists the marked weeks to the gate was written before this and before the gate moved.
- Request 0012 was written for week 15 as an ordinary week. It was withdrawn before any number was given, by a commit that says why, and request 0013 replaces it with a die of four sides. Requests 0009, 0010, 0011 and 0013 now wait.
- Weeks 12 and 14 are weak: bakers cut their baking on 2 and 3 February, and one plant stopped at Padre Hurtado on 17 February. The room read both as not marked, as the first calendar read one attack on one lorry. It is in section 13.
- Finding, by the lookup, read on the image. A price for telex at last: at the state telegraph's public booths in May 1972, "Un minuto tiene un valor de E° 87,75". The paper does not say to where.
- Finding, by the lookup, read on the image. The textile committee in June 1972: the social area's mills made 14,005,113 metres of cloth in 1971. Ex-Yarur's looms are given at about fifteen million metres for January to June 1972. The two do not sit together, and what each counts is not known. Neither is in the exams or in spike 6 yet.
- Finding, by the lookup. ENTEL's circuits north were cut by rain on 27 and 28 August 1972 and La Serena was cut off. It is the one cut of a trunk found in the paper for 1972.
- Nothing was found in any month about CORFO's telex to the mills.
- Still owed from before: the engineer's report from Havana in draft before week 14, the rest of the Ericsson lookup, Peter's count of the twelve sheets, and his gate page.

### Week 12: the exchange, nine items, the mills rebuilt for a held seed, and the clerk rehearsed

Christopher answered the report that closed week 11 on 28 December 2026. His rulings are entered here and in sections 6, 8 and 13. The week is 31 January to 6 February 1972.

- **[settled]** Request 0009 has the number 453432, request 0010 has 141155 and request 0011 has 322645. The withdrawal of 0012 stands. Request 0013 waits without a number: the gate falls at the end of week 14, and week 15's number is given at the gate.
- **[settled]** Weeks 12 and 14 are not marked. Requests 0009 and 0011 stand as ordinary weeks.
- **[settled]** The exam of October 1972 is scenario R, by the record. No line was cut. The exam of March 1973 is settled as drafted, with the room's words against it kept in it. Both are fixed. Beer and Winn stay owed, as additions.
- **[settled]** The mills. Christopher holds the seed. He runs the mills' paper to files once a turn and commits them. The room opens a day's file when that day comes. He runs the score at a gate. The clerk is a sitter by way A, one sitting a week, with that week's papers and Peter's written rule for the sheet, and her time is counted. The line die falls on the four lines from 7 February. The truth has stock and a recipe, to the March exam and not past it. The six-day week stands. Plants 101 to 104 stand until they are numbered inside the seal.
- **[settled]** The visit to the exchange. Every line found for the maker stands. The pair open shows 120 volts and one wire is at earth. The unit has a local key, and with it the unit holds the line and CORFO sees nothing. The time is printed as 09.11. An answer-back is the number first and then the name in letters. A line closed to every caller but one: not at this exchange today, and the engineer will ask Sweden. The Telégrafo gives a relay of its own on rent and its man fits it. The box is not passed this month: a drawing first, and a second visit no sooner than week 14. Peter is told what his meter shows and what he hears, and writes his own page.
- **[settled]** No figure for the clock's trimmers.
- **[settled]** Emilia's card for a teleprinter with no node is written by the room as Emilia. Peter checks it, and one sitter tries it at a bare machine before 7 February.
- **[settled]** By Flores. Peter goes to the exchange on Monday. Sebastián revises the list to nine items at most, with fibre in stock, fuel in stock and cloth sent out among them. Peter says what it costs in bytes and RAM, and Emilia what nine turns a day cost a worker. From 7 February the same sheet is on the minister's desk and on Sebastián's at ODEPLAN. The node gives little for four mills until the reader is a machine and a plant keeps a norm, and Peter brings to the gate what a node that keeps a norm costs. The gate stands at the end of week 14.
- **[settled]** Every message from Christopher ends with the line "End of message." It is in CLAUDE.md.

The draw.

- Verified. Request 0009 was drawn on 453432 when the week opened: part-first 36, part-second 40, street 14. No part died and the street was open. The log was committed and pushed on its own before Peter was told. The numbers for 0010 and 0011 stand beside their rows in the log and are not worked out.
- Requests 0010 and 0011 were pushed before the line die was ruled, and each has its number. A request changed after its number is given is a request the room could steer. So the line has requests of its own, 0014 for week 13 and 0015 for week 14: twenty-four dice of twenty sides each, one for each plant and working day. They wait for numbers.
- The room writes the days that fall into `outside/economy/lines.toml` when the week opens. `outside/mills --open` and `outside/score` read it.

Peter's week. What ran, ran in the room's node as his sheets have it, with `outside/trial`.

- Monday. He was told the measures and the engineer's eight answers, and wrote `inside/exchange-visit.txt`. His reading: the node stands between the unit and her machine and not on the Telégrafo's pair, the hand switch of sheet 3 goes, and the 150 volts of sheet 4 stay or go by a measure he has not made.
- Not measured: the loop of the teleconectador on his bench with its local key down. No source on the shelf gives its volts or its current, and the room does not invent what a meter shows. It is asked of Christopher.
- Verified, trial 4. An answer-back of figures alone, a figure and a space and figures, followed by a sector that forgets its line keys, is taken as a turn of hers: `4 17 . 3`. An answer-back as the Telégrafo is now settled to set it, the number and then the name in letters, is not taken, line keys or none. So the claim that the line costs no byte rests on the answer-back's form, which is the Telégrafo's to keep.
- Verified, trials 5 and 6. Every item of the pilot's form is taken and counted. The receipt, item 7, is taken and not counted. An item keyed again takes a new count. An 8 kills the line. A new day prints the old report, empties the store and is taken with a count of 1. The same day keyed again is counted and empties nothing. With the hand switch to the line her keys print nothing and nothing is taken.
- Verified, trial 5. The report does not outlive a mains cut: the program empties the store when it starts. The listing says so, and now the page does.
- Verified. `outside/second` made trials 4, 5 and 6 on both emulators and the two agree: 68 keys and moves and 215 characters for trial 4, 119 and 564 for trial 5, and trial 6 with no difference told. The mains and the hand switch are among the moves.
- Finding, on paper. Nine items cost the pilot's program almost nothing in bytes and fit in RAM: ten items of eight cells and her line are six of the sixteen registers. What they cost is the receipt, which has no figure left. `inside/mills/nine-items.txt` has three ways. Nothing of it is written or burned.
- Finding, on paper. The card's form is the pilot's form for items 0 to 6 and no further. On the card 7, 8 and 9 are stocks and cloth sent out. In the program 7 is the receipt, and 8 and 9 kill the line. `inside/mills/tarjeta-a-mano-1-check.txt`.
- Finding. The units of items 3 to 9 were written nowhere inside the seal. The card needed them, so they are written for the first time on `inside/mills/nine-items.txt` and asked of the minister.

The mills, rebuilt.

- `outside/mills <the seed> <the first day> <the last day>` writes each working day's paper to its own file under `outside/economy/paper/`. `outside/mills --open <a day>` prints one day as CORFO has it. `outside/score` counts every figure by what became of it. Verified: 55 checks, seen to fail first.
- The truth has nine items. A mill has a capacity for cloth, a norm of yarn for a metre and a norm of fibre for a kilogram of yarn. It carries fibre, yarn, fuel and unsent cloth from day to day. Fibre and fuel come by the lorry, three days in ten. A day's yarn is bounded by the fibre in stock, and a day's cloth by the yarn and the fuel.
- The printed figure used for the mills' size is Sumar's cotton plant as planned for 1973: 21,600,000 metres of cloth in the year. Its scope can be said: one plant, one year, three kinds of cloth together, a plan and not an output. Over 305 working days it is 70,800 metres a day, and no mill is drawn larger. The floor of 10,000 metres a day is the room's.
- Set aside. The social area's 14,005,113 metres for 1971: the paper does not say which mills or which cloth. Ex-Yarur's two totals for January to June 1972: they differ from each other and are each larger than the whole social area's year, and what each counts is not known. Sumar's first quarter of 1972: the exam holds two of its eight kinds of cloth and no total.
- Finding. The score's floor is what a faithful copy of every whole line gets right. A figure that came shaded is under the floor and the sheet is not charged with it. The system's own loss is two counts: figures that came true and whole and that the sheet lost, and figures the sheet made up.
- Finding. The score names no mill and no day, and still tells the room something: a count of shaded figures that is a multiple of the days says how many mills shade. Christopher ruled that the room is told the counts.
- Not built: a check of a mill's figures against each other. The recipe makes it possible. Cloth that is more than the yarn allows is a shaded figure that arithmetic can catch. It is Peter's to think of, and he has not been told.

The clerk, rehearsed.

- Verified, once. A sitter by way A with no tool was given the clerk's brief, Peter's rule and six days of paper from a seed of the room's own, and made a week's sheet. `outside/score` read it as it was written. Of 216 figures 209 were right on the sheet against a floor of 206. The sheet lost none and made up none. She read all three spoiled lines right by the rule. The record is `outside/sittings/week-12-clerk-rehearsal`. It was made with `SITTER_MODEL=claude-sonnet-5-6`, which is another model than the rule's author.
- Finding, from her report. The rule is silent on four things: whether a figure sent twice is a doubt, whether one missing line is a doubt, the order of the rows, and whether "la cuenta de las dudas" is the list or its number. Peter is not told by the room. They are the kind of thing the first true sitting will bring him.
- Finding. Her own estimate is twenty-five minutes for a week of four mills. It is a judgement and not a measure. **[proposed]** The clerk's time is counted as her sittings at the node were: half a minute for each line read and a minute for each doubt. For four mills that is about two hours a week.
- Finding. A sitter's context carries the user's address of electronic mail, in a reminder the program that starts her attaches. `given.txt` strikes it out and the raw file that holds it is never committed. She said she saw it and did not use it. She also said the setting looked like Cybersyn to her.
- Departure, entered in section 12: the clerk makes a week's sheet at one sitting. The minister has a sheet each morning.

Emilia's card for a teleprinter with no node.

- The room wrote it as Emilia, `inside/mills/tarjeta-a-mano-1.txt`. Peter checked its form against the pilot's program.
- A bare machine, for the sitting, is the room's node with a program of the room's own that goes nowhere: it prints her keys and nothing else. Verified with `outside/trial` before she sat. There is no exchange in it, so the calling key, GA, the number and the clearing key were not tried.
- Verified, once. A sitter by way A sat at it with the first card and three days of figures: 38 turns, 369 keys, three quarters of an hour by the rate. The record is `outside/sittings/week-12-bare-1`, made with `SITTER_MODEL=claude-sonnet-5-6`. No word of the project stood outside the brief and she used nothing but her keyboard.
- Her word was no. She gave six lines for the card and asked that its blanks be filled. They are in `inside/mills/tarjeta-a-mano-2.txt`, in her words and where she said.
- Finding. The line of item 0 is the weak place of the form by hand. She copied the card's example and sent Tuesday's figures under Monday's day. Every other slip she made spoiled one figure. This one moved nine and put them over nine good ones. By Peter's rule for the sheet the clerk then has Tuesday's figures in Monday's row and nothing for Tuesday.
- Finding. The pilot's program does no better. Trial 6 has it: the same day keyed again is counted and empties nothing, so the next day's figures would go over the last day's in the store. Only a reader that knows the date can catch a wrong day. Peter gave the clerk a tenth rule for it, `inside/mills/regla-de-la-hoja-2.txt`.
- Finding. The room's mills never get the day wrong: no habit of theirs touches item 0. The truth was settled without it. Whether a wrong day joins the slips is asked of Christopher.
- Finding. In a long sitting the program that starts the sitter puts messages of its own to her: twice it asked her to say in a few words what she was doing. They are in `given.txt`. They are not the room's and say nothing of the project.
- A second sitter was started with the second card and the same brief. She struck 455 keys in 48 turns and wrote no report: the account that pays for her reached its limit first, and her session ended with that notice. Way A did not fail. Her keys and her page are kept in `outside/sittings/week-12-bare-2`, and her word does not exist. The notice stood in `report.txt` in commit `1e728f2` and was taken out in the next.
- Finding. A sitting can be cut off by the account's limit and still exit as a success with its tools clean. `outside/sit` does not tell a report from a notice. The room read the file.
- Verified, once. A third sitter, with the same brief and the second card: 31 turns, 535 keys, three quarters of an hour by the rate. The record is `outside/sittings/week-12-bare-3`, on the same model. Her word was yes for Monday, on three conditions: the plant's number and CORFO's number written on each card, and one line more, that the week's papers of figures be kept. That line is in `inside/mills/tarjeta-a-mano-3.txt` and has not been tried.
- Finding. She made the same slip as the first sitter, the card's example copied on Tuesday, and this time the card mended it: she compared her page with her figures before the end, sent the right day whole and then Monday again whole. That is twenty lines more. By Peter's second rule the clerk then has all three days right, with two doubts. Had she not compared, nothing would have shown it.
- Finding, hers. A dash on the sheet has two meanings: a figure nobody counted and a figure forgotten. The form cannot tell them apart.
- Not tried by anybody: the call. The calling key, GA, the number and CORFO's name are first tried on Monday 7 February, by four mills.
- Verified. `outside/spike0` ran 270 checks, all passing, after the mills were rebuilt.

### Week 13 opens: the rulings of 29 December, a sitter with no report, the mills' paper that is not there, and the wrong day

Christopher answered the report that closed week 12 on 29 December 2026. His rulings are entered here and in sections 7, 8, 12 and 13. The week is 7 to 13 February 1972. It is open and not closed.

- **[settled]** Request 0014 has the number 345652 and request 0015 has 365613. Request 0011 has 322645 from before. The two for week 14 are not worked out until that week opens.
- **[settled]** The teleconectador's own loop shows 40 milliamperes and 120 volts, from the mains. A wrong day in the line of item 0 joins the mills' slips from the next turn's paper. The answers die is settled for phase 0. The relay is due in week 15 and Sweden's answer in week 18. The clerk's rate and the charge for a visit are settled. Plants 101 to 104 are Sebastián's numbering. Each is in section 7, 8 or 12.
- **[settled]** The engineer's report from Havana is heard at the gate, with Quintana in the room, and not before. The room drafts it outside the seal, each line marked. Christopher settles it at the gate.
- **[settled]** If a number is needed to reach CORFO, the Telégrafo's man writes it on each card at the machine. No telex number is invented.
- **[settled]** By Flores. The units stand, and Sebastián checks each against the largest mill. A stock is sent only on a day it was counted, and a sum is never sent as a count. Each mill counts its fibre and its fuel at least every Saturday. Between counts the sector keeps the sum, and the sheet shows which is which. The sheet has two marks: not due, and due and did not come. Each mill's row goes back to it each morning with its marks and the clerk's doubts. The card names the two offices that read.
- **[settled]** By Flores, held for the gate: what each figure is for and whether a mill is told; that no assembly agreed that ODEPLAN reads; the tenth item and the receipt's way. Peter draws sheet 3 again with the node in the unit's loop. He brings to the gate his gate page, the cost of a node that keeps a norm, and the bill for twenty.
- Request 0010 was drawn on 141155 when the week opened. No part died and the street is open: forty hours. Request 0014 was drawn on 345652. One line of the twenty-four fell: Rayón Said's on Wednesday 9 February. Each log was committed and pushed alone. The day is in `outside/economy/lines.toml`.
- Verified. `outside/sit` exits non-zero when a sitter writes no report. Five checks were seen to fail first. Her report is the last word of a session that was not cut off. On the kept records it says of the second bare sitting of week 12 that she wrote none, and gives the notice as the reason. It has not been run end to end with a live sitter since the change. The notice stays in the history, as ruled.
- **Finding. The mills' paper for 7 to 19 February is not in the repository.** Christopher's message says it is committed under `outside/economy/paper/`. The room fetched from origin seven times on 29 December 2026 and found no such folder, there or in the working tree. The room cannot write it: he holds the seed. So no day of the mills' sendings has been opened, the clerk has not sat, no sheet exists, and week 13 cannot close. Everything that did not need the paper has gone on.
- Finding. The card's calling key, GA and number do not agree with the Telégrafo's letter. Its four lines to CORFO are permanent circuits: no calling, no clearing, the current on all day. No number is needed and none was invented. The fourth card has no call. Cards 1 to 3 never went to a mill.
- On Peter's desk in week 13, all paper. The fourth card, by the room as Emilia, and his check of it: `inside/mills/tarjeta-a-mano-4.txt`. The third rule for the sheet, with its two marks and the office's sum: `inside/mills/regla-de-la-hoja-3.txt`. Sebastián's check of the units and the fibre's sum: `inside/mills/units-and-sums.txt`. Sheet 3 drawn again on what he measured: `inside/node/sheet-3-second-drawing.txt`. What a node that keeps a norm costs: `inside/node/norm-node.txt`. The bill for twenty: `inside/bill-for-twenty.txt`. What a figure is for, the assemblies, and the tenth item: `inside/mills/what-a-figure-is-for.txt`.
- Hours charged in week 13 so far: 4 h 45. The unit's loop measured as a trial, half an hour. The check of the card, a quarter. Four stages of sheet 3 drawn again, four hours.
- Finding. The second drawing puts two of the Telégrafo's relays on each node and takes the 150 volts off it. The node is dead beside a unit with its mains off, because the unit's loop is. The labels of the relays are unread until week 15, so the drawing has no figure for either coil.
- Finding. The fourth card has not been tried by a sitter. It differs from the third in its call, in when the store is sent and in the row that comes back.
- Finding. Sebastián's check rests on a bound of the room's: no mill of the twenty weaves 75,000 metres in a working day. His other figure, that no mill holds more than about forty working days of fibre, is invented.
- Finding. The sector cannot keep the fibre's sum between counts. Fibre used is not an item: it is yarn spun times a norm the sector does not have. Peter gives three ways in `inside/mills/units-and-sums.txt`. The third rule has the third, no sum, until Flores chooses.
- Finding. The ruling that each mill's row goes back each morning cannot be played as the mills are built. Their paper is written once a turn and they read nothing. The clerk sits once a week. The card and the rule say what a mill does with its row, and no mill does it.
- Finding. In this turn's paper the room's mills send both stocks every day. The ruling is that a stock is sent only when counted. The paper stands as made, so the sheet will show a count on days when the rule expects a sum.
- Verified. A wrong day in the line of item 0 is built, for the next turn. Twelve checks were seen to fail first, and a thirteenth is on the record in `mills.toml`. One check of the room's was wrong and was mended: a nought on both days is right by chance. From Monday 21 February 1972 a mill may key the line with the working day before, by a habit drawn from the seed, up to one day in ten. A check holds `outside/mills` to a hash of the paper of 7 to 19 February taken before the change, with the checks' own seed. The score counts two things apart: figures sent under another day's number, and figures in the row they fell into. Neither is in the floor.
- Finding. One wrong day costs up to eighteen figures on a sheet copied faithfully: the nine sent, and the nine they fell over. A figure that is the same on both days is right by chance. Only a reader who knows the date catches it. Peter's tenth rule tells the clerk to doubt it.
- The engineer's report from Havana is drafted in `outside/letters/havana-report-draft.md`, each line marked found, settled or invented. No new lookup was made for it. The room invents no type number and no maker of the planes. Five choices in it decide something of Peter's work, and the draft says what each does.
- Request 0016, the purse at the gate, was pushed on its own and listed as waiting. It is drawn on Flores's word that the gate is taken.
- Verified, by a lookup. The paper's numbers for four gatherings were read, as owed for the marking rule by size. They are in `outside/calendar-1972-lookup.md`. By size the count of marked weeks is seven as read. The paper gives the opposition's march 80,000 and its own side's a million. Carabineros, in the same paper, give 180,000 and 480,000. Read from the Archive's machine text and not from the page.
- Verified. `outside/spike0` ran 288 checks, all passing, after the wrong day was built. The checks are run from the repository's root: run from `outside/`, nine fail on a path and prove nothing.

### Week 13 closed: the paper found, the first sheet, the fourth card refused, and the second form

Christopher answered on 29 December 2026, a second time that day. His rulings are entered here and in sections 5, 8, 12 and 13.

- **[settled]** The mills' paper for 7 to 19 February is committed. The command had not been run before. The room fetched and found twelve days.
- **[settled]** The row goes back and the mills do not answer it: a departure for this turn. From the next turn the mills count their stocks every Saturday, and on other days by a habit drawn from the seed. One sitter tries the fourth card. The crowd lookup was right to send, and its seven weeks go to the gate. Request 0016 waits for the gate with request 0013.
- **[settled]** By Flores. From Monday 21 February item 6 is fibre used, and electricity leaves the daily form. Until then no sum of fibre is in force. A figure that will not fit six moves the unit up for every mill, and 999999 is never sent. Sheet 3 goes to the Telégrafo's engineer this week. Peter's prices are for the gate.
- Verified. The six days of week 13 were opened with `outside/mills --open`, with Rayón Said's line down on Wednesday 9 February. What it held came on Thursday.
- Verified, once. The clerk sat by way A with the six pages and Peter's fourth rule. The record is `outside/sittings/week-13-clerk`, made with `SITTER_MODEL=claude-sonnet-5-6`. She used no tool and no word of the project stood outside her message. Her sheet is `inside/mills/hoja-semana-13.txt`: twenty-four rows and two doubts. The room took the fences of her answer off and changed no figure.
- The clerk's time by the settled rate: 229 lines read and two doubts, 116 and a half minutes. Her own estimate was thirty minutes.
- Finding. The score's reader takes all twenty-four rows. The room has not scored the sheet and cannot: Christopher holds the seed.
- Finding, hers. The rule does not say that one figure missing on a weekday gets a doubt. She wrote one. The rule does not fix the order of the rows.
- Finding. Read as the minister would read it, the sheet shows one mill with less fuel in its store on Saturday than it burns in a day. The room does not know whether it is true.
- Verified, once. A sitter by way A sat at the bare machine with the fourth card: 38 turns, 418 keys, three quarters of an hour by the rate. The record is `outside/sittings/week-13-bare-4`, on the same model. Her brief gave her three days, a storekeeper's notebook with two subtractions, and a row typed back as the office would send it.
- Her word was no. Five conditions. They are in `inside/mills/emilia-sat-a-mano-4.txt`, in her words.
- Finding. Nothing on the card takes back a figure sent in error. She sent a subtraction as a count, against the card, and it stands on the page as a count. She proposes a turn of an item with no figure. The pilot's program refuses that turn.
- Finding. A line left with no `+?` is taken by Peter's rule 7, with a doubt. She left one because it was wrong. The room's mills only ever leave the end off a true figure, so the score counts such a line as read right. Her slip is one the mills do not make.
- Finding. She read the row that came back rightly, and had to count nine places to do it.
- Finding. The room ran `outside/seat --count` once while she sat. It struck no key. Her count of 38 turns agrees with her own report.
- Verified. The second form is built for the next turn. Fourteen checks, thirteen seen to fail first. From Monday 21 February item 6 of the truth is the fibre the yarn took, and a stock is sent only on a day the store was counted: every Saturday, and on other days by a habit drawn from the seed, up to one day in two. The score does not count a stock that was not due among the figures owed. The paper of 7 to 19 February is held to its hash. `outside/spike0` passed after it.
- Finding. The meter read once a month is not built. Nothing reads it, and how it travels is not ruled.
- Finding. A mill could read the rows of the turn before. Three ways are in `outside/economy/design.md`, for the gate. The paper would then follow from the seed and from a sitter's sheet, and not from the seed alone.

### Week 14: the second sheet, a mill that stopped, and what stands ready for the gate

The week is 14 to 20 February 1972. The gate is Flores's to take on Sunday 20 February.

- Request 0011 was drawn on 322645 when the week opened. No part died and the street is open: forty hours. Request 0015 was drawn on 365613. One line of the twenty-four fell: Algodones Hirmas's on Friday 18 February. Each log was committed and pushed alone. Requests 0013 and 0016 wait.
- Verified. The six days of week 14 were opened. What the dead line held came on Saturday.
- Verified, once. The clerk sat by way A with the six pages and the fourth rule. The record is `outside/sittings/week-14-clerk`, on the same model. Her sheet is `inside/mills/hoja-semana-14.txt`: twenty-four rows, three of them empty, and eleven doubts. Her time by the rate is 209 lines and eleven doubts, 115 and a half minutes. Her own estimate was thirty minutes again.
- Finding. The score's reader takes forty-eight rows from the two sheets. The room has scored nothing.
- Finding, hers. One page of the room's showed a mill's lines and then "no paper" under them. It was the day after a dead line: what the line held, and nothing of the day's own. She read it rightly and said that she could not be sure. The room's page was at fault. It is mended, with a check seen to fail first: a page shows lines or "no paper" and never both. Of the twelve pages the clerks were given, that one line is the only difference.
- Finding, hers. Peter's rule said thirteen columns. A row has eleven. The error stood in every rule from the first. She followed the examples. His fifth rule has eleven.
- Finding. The first sheet showed one mill with half a day's fuel on Saturday 12 February. The second sheet shows that mill weaving half of Monday and nothing for three days. The sheet was right, it was two days old when it was read, and nothing in the room's economy acts on a sheet: a lorry comes by the seed. The score counts figures and not days lost.
- Finding. The room's mills count their stores without error. On the first sheet each mill's fibre used, taken from its stocks and what came, is the same multiple of its yarn to the third place on every day. A reader divides a mill's hidden norm out of one week of paper. Peter read it as books sent for counts. It is the room's truth showing through.
- On Peter's desk in week 14, all paper but a quarter of an hour: the first sheet read, `inside/mills/first-sheet-read.txt`; the fifth rule and the fifth card, for 21 February, and his check of the card; the count of the twelve sheets, `inside/sector-count.txt`; Sebastián on electricity, `inside/mills/electricity.txt`; the gate page, `inside/gate-2.txt`, with the second sheet at its foot.
- Finding. The count of the twelve sheets is the lookup's reading of week 10, set out by Peter. The room has still checked none of it on the page.
- Finding. The fifth card carries three of Emilia's five conditions. The other two wait on Flores: a line with no `+?`, and a way to take a figure back. Nobody has sat with it.
- Ready for the gate. The two sheets, for `outside/score "<the seed>" 1972-02-07 1972-02-19 inside/mills/hoja-semana-13.txt inside/mills/hoja-semana-14.txt`. Peter's gate page, his prices and his bill. The Havana report in draft. The phase 1 rules in draft, with seven weeks marked by size. The room's answer on reading rows. Requests 0013 and 0016.
- Verified. `outside/spike0` ran 303 checks, all passing, after the page was mended.

### The gate out of phase 0: Sunday 20 February 1972

Christopher's message of 29 December 2026 took the gate as Flores and ruled thirty-one points. This block has them in his order. What was built for them is in `outside/economy/design.md`, with what is wrong with each.

The seed.

- **[settled]** Christopher lost the seed that made the mills' paper of 7 to 19 February. The paper and the two sheets stand. That fortnight is never scored, and the gate was taken without a score. Ruled by Christopher on 29 December 2026. The departure is in section 12.
- **[settled]** The guard. On its first use `outside/mills` writes a mark of the seed to the repository, a short salted hash. After that `outside/mills` and `outside/score` refuse a seed whose mark differs, and say so. Ruled the same day.
- Verified, with checks seen to fail first. The mark is `outside/economy/seed-mark.toml`: a salt, and four figures of the SHA-256 of the salt and the seed. The same seed passes. Another is refused with "mark differs" and nothing is written. Finding. The mark is four figures and not eight. The salt and the mark are public, and a longer mark would let anyone test a guess at the seed. One wrong seed in 65,536 passes. The mark keeps whatever was typed on the first use, a slip included.
- **[settled]** A new seed from Monday 21 February. Each mill's levels are fixed in `mills.toml` from what its paper of the fortnight shows, and each stock opens from its last figure on paper. Habits are drawn from the new seed. Ruled the same day.
- Verified. The record holds each mill's capacity, its three norms and its four stocks, with the working beside them. Only habits follow the seed. Finding. A level worked from paper carries whatever the mill did to its paper: a shade in the fortnight is now in the mill's capacity as truth. The habits are drawn afresh, so nothing the two sheets seemed to show of a mill's character carries. Yarn in stock was never on paper and is the room's figure. Mill 102 opens with one kilogram of fibre and a day and a half of fuel. The room wrote the levels down, and so knows them.
- **[settled]** Christopher runs the mills once a week. The command takes the week, the rows that went back to the mills the week before, and Flores's acts of that week. Ruled the same day. It overtakes the turn of four weeks for the mills' paper.
- Verified. `outside/mills` writes one week, Monday to Saturday, in order, and keeps what it was given in `outside/economy/weeks.toml`. A mill that answers sets each row against its own paper and sends again what differs, on the Monday. The first week takes no rows. Finding. Every answer is up to a week late, because the paper is written once a week and the card says the row goes back each morning. The record of weeks is as much needed as the seed, and no mark guards it.
- **[settled]** Flores's standing orders are a file inside the seal. The mills' truth obeys them within the week, after the days the reading took that week, from the line to the desk. Ruled the same day.
- Verified. The file is `inside/standing-orders.txt`, and the command reads its words in capitals. Under an order a lorry is asked for on the morning a faithful copy of the paper on the desk would show the mill under the order's days. A line that was down holds the asking back a day. An order the command cannot read is refused by its number. Finding. It is not broken, and it does not close the loop. The week's paper is written before the clerk reads it, so the truth obeys what a faithful copy would show and not what her sheet showed. A figure she loses stops no lorry. The days the reading took are for the same reason a standing figure in the record, one day. A lorry asked for always comes, the day or the next, with four to six days' load: nobody ruled that.
- Finding. The form has no item for fuel taken in. The office's sum of fuel sees what was burned and never a lorry, so after a lorry it reads low until the next count. Peter's paper says the committee asks once and waits for a count. That is his reading and the room built it.
- **[settled]** A count differs from the book, by a small error and by a loss drawn from the seed. Ruled the same day.
- Verified. From the second form a store loses up to three parts in a hundred of the day's use, and a count is off by up to one part in a hundred of the store. The figure a mill owes is its count. Finding. In a large store the error swamps the loss. Mill 101's fibre is some twenty-eight days' use: one part in a hundred of it is more than a quarter of a day.
- Verified. `outside/spike0` ran 345 checks from the root, all passing. Forty-three are new, in `outside/checks/test_weeks.py`, and each was seen to fail first. Two checks of the old command were taken out and one changed, because the command no longer writes or scores the lost fortnight: the same paper is now asked of the harness, and the twelve committed files are held to their hash.
- Finding, the room's own fault. One new check ran the old command before it knew its new folder, and wrote six pages for 21 to 26 February into the real paper folder under the checks' own seed. They were never committed. The room removed them unread. Every check of a command now gives it a folder of its own.
- Verified, as a rehearsal. Two weeks of the real record ran in a scratch folder under a seed of the room's own: both lorries for mill 102 were asked for on the first morning, and mills answered their rows on the second Monday. Nothing of it is kept.

The draw.

- Request 0016, the purse, was drawn on 131343: cut by a tenth. The log was committed and pushed alone.
- Request 0013 was withdrawn before any number was given, in a commit of its own. Request 0017 replaces it, at phase 1's odds: the part in two nodes, the gate's feast and its die for more, the street in a week that is not marked, the Telégrafo's relay, and the four lines on six days. It is pushed, the asking is recorded, and it waits for Christopher's number.
- The odds for phase 1, the marking of a week and the four rules are in section 8.

The Havana report.

- **[settled]** Every line of the draft that was found or settled stands, and Christopher ruled the invented lines one by one on 29 December 2026. The report is `inside/report-from-havana.txt`, as the engineer's own. Each invented line is in section 12.
- Finding. Six invented lines of the draft were not among those ruled, and the report leaves them out: that he worked beside two of the four who built the drivers; what they said of a part they could not get; that he had two days of the amplifier's designer; how the level for a one is set, by a trimmer for each plane; how the sense wire is ended and run; and that he saw the four machines for printed circuits and has no drawing of them. The draft stays as it was.
- The report puts no figure on the timing drawing, names no type number and no maker, and says nothing of what three wires do to the amplifier. That last is Peter's to read.

Flores at the gate, Sunday 20 February 1972. Each line is **[settled]**, ruled by Flores on 29 December 2026.

- **[settled]** He takes the gate. Peter's page, `inside/gate-2.txt`, is the account of phase 0, and he accepts what it says is not true.
- **[settled]** Phase 1 runs to the end of week 46, Sunday 1 October 1972.
- **[settled]** The weight goes on the sector machine. Its first work is the reader: the sheet each morning and the fibre's sum, before any balance.
- **[settled]** Twenty mills come onto the sheet by teleprinter and card, as lines can be had. Nodes go to the four mills only, where they show what they add.
- **[settled]** The pilot has $12,000 and no more. Peter proposes order 3 inside it, priced: two more nodes, a third PROM for each of four, sheet 6, and what the sector machine's first drawings need.
- **[settled]** From Monday 21 February the clerk makes the sheet every morning.
- **[settled]** A standing order. When a sheet shows a mill with under two days of fuel or of fibre, the textile committee telephones that mill the same morning and a lorry is asked for.
- **[settled]** Marcela asks the four assemblies this week whether ODEPLAN may read their rows. Until they answer, ODEPLAN has the four mills' sums and not their rows.
- **[settled]** When they have answered, each mill is told what every figure is for, on the card.
- **[settled]** The third PROM: yes, for a norm the plant states and changes, with each change shown upward.
- **[settled]** A line with no `+?` has not come. A figure is taken back by its item with no figure. Both by hand from Monday, and in INFORME at its next writing.
- **[settled]** The row sent back is the receipt. There is no tenth item. Electricity comes from the company's account each month.
- **[settled]** Quintana, in the room. Havana's order goes in April. Thirteen planes are ordered for Santiago with it if $2,000 reaches Havana by 31 March. They are in Santiago no sooner than August. A wound set of transformers comes with them, and an assembler and the amplifier's designer come for a fortnight.
- **[settled]** The $2,000 is approved and falls on the pilot's sum.
- **[settled]** Peter says what Quintana and Beer each refuse in this plan. Flores rules on a refusal when he has read it.

The sixth card.

- **[settled]** A sitter tries the card before 21 February. Christopher's word of 29 December 2026. The room's reading of Flores's item 8 was right.
- The fifth card never went out. The room, as Emilia, wrote the sixth on the gate's rulings: `inside/mills/tarjeta-a-mano-6.txt`. It is the fifth with six changes. A line with no `+?` does not count. A figure sent by mistake is taken back by its number and `+?` with no figure. The row that comes back is the receipt. Electricity comes from the company's account. ODEPLAN has sums and not rows until the assemblies answer. Under two days of fuel or of fibre the committee telephones.
- Verified, once. One sitter tried the sixth card by way A at the bare machine, on the model of the earlier sittings. The record is `outside/sittings/week-14-bare-6`. The tool found no word of the project outside the brief and no tool but her keyboard. Forty-nine turns, 506 keys, an hour with the seating.
- Her word is no, with four conditions and six wishes: `inside/mills/emilia-sat-a-mano-6.txt`. Finding, hers. A day sent under another day's number is mended by sending that other day again, and that leaves behind the stocks that were not its own. The rule for taking a figure back is elsewhere on the card and nothing joined the two. Followed to the letter the card leaves CORFO a count nobody made. The card also says a key that writes nothing means the line is cut, and four keys never write. The plant's number went out blank.
- Finding. She sent the meter as a line 10 and took it back as `10 +?`. Peter's sixth rule has no item of two figures, and by its rule 8 reads neither line. The room's mills never take a figure back and never send a line 10.
- The room, as Emilia, wrote the seventh card with her four conditions and three of her wishes: `inside/mills/tarjeta-a-mano-7.txt`. Nobody has sat with it. Whether it goes out untried is in section 13.
- Finding. The room looked at her page once while she sat, with `outside/seat page`. It struck no key and her count is unmoved, but the room had said it would not touch her seat during a sitting.

Peter's desk after the gate, Sunday 20 February 1972.

- On paper: the minister's standing orders; the sixth rule for the sheet, `inside/mills/regla-de-la-hoja-6.txt`, with the sheet each morning, the line with no `+?`, the figure taken back, an AVISO under two days, and a line of sums for ODEPLAN; the ledger's block after the gate; and the page the minister asked for, `inside/minister-after-the-gate.txt`.
- The page prices order 3 at $3,994 to $4,394 with its trip, of the $8,800 left after the purse and Havana. It says what Quintana and Beer each refuse. Flores rules on each when he has read it.
- Finding, Peter's. The planes are in Santiago no sooner than August and the phase ends on 1 October. The sector machine's first work, the reader, is done by the clerk for most of the phase.
- Finding, Peter's. The sector machine wants four kinds of TTL that are in no catalogue record here: a dual flip-flop and gates of three, four and eight inputs. He asks for them by Texas Instruments' numbers. Admission is Christopher's.
- Finding. The sixth rule gives the clerk a second sum to make, the line for ODEPLAN, and a table to hold each row against. No clerk has sat with it.
- An hour is charged for the sitting, on a Sunday and outside the forty. Charged to date: 252 hours 8 minutes.

## 11. Spikes still needed

A spike is a short experiment that proves one thing before anything is built on it. These are in order. Each ends in findings written into this document.

0. **The loop on a factory node.** Pin a third-party 4004 core. Wire a program store, RAM and one teleprinter port round it. Run headless. Have the harness type at the teleprinter and read what is printed. Run the Busicom ROM as conformance. Done on 20 December 2026. The findings are in section 10.
1. **The phase 0 toolchain.** The mainframe is off-stage and no sector machine exists yet, so something must turn mnemonics into PROM contents in November 1971. Candidates: assembly by hand on paper; Intel's own assembler held in four PROMs, if an image survives; a stand-in for Intel's FORTRAN IV cross-assembler, treated as off-stage. Closed by ruling on 20 December 2026: assembly by hand. The ruling is in section 5 and the findings are in section 10.
2. **The loop on a sector machine.** Pin SIMH. Boot its PDP-8 headless with FOCAL 1969. Measure the words left free. Check whether FOCAL has a random function. Check how a 110-baud teletype machine meets a 50-baud telex line. Begun on 22 December 2026 with a survey of cores, in section 10. Open SIMH was pinned on 27 December 2026, a run replays exactly, and what an 8/S did not have is refused. FOCAL is not yet run by any check, and the words free and the 50-baud line are not measured.
3. **The line.** A harness that carries five-bit characters at 50 baud between emulators, and can cut a line.
4. **The second emulator.** An independent 4004 implementation that runs the same PROM contents. Run on 21 December 2026 on every PROM burned to that day. The findings are in section 10. It is run again on each PROM Peter burns, with `outside/second`.
5. **1,024 bytes.** Struck by Christopher on 20 December 2026. Whether the program fits is the first build's own risk. It is taken in the campaign and not rehearsed.
6. **The synthetic economy.** There is no plant data. Something outside the seal has to play the plants. Its design was settled by Christopher on 28 December 2026 and built that day: nine items, stock and a recipe, a seed he holds, paper on file, and a score by cause. Section 10, week 12, has it. What stood here before: The smallest version was built on 28 December 2026: four mills that send by hand. The design is proposed in `outside/economy/design.md` and waits for Christopher. The findings are in section 10.
7. **One round of balance on the sector machine.** A rehearsal of the room's own, asked for by Christopher on 28 December 2026: one settling of cloth across twenty mills, in FOCAL of 1969 on the stand-in, priced in words, serial seconds, characters on the line and rounds. Run on the same day. The findings are in section 10. Not yet rehearsed: two goods, and a mill that shades its norm.

### Lookups still owed

- The sector count of ODEPLAN's 1962 table, and a copy of the table itself.
- An MCS-4 Users Manual dated 1972 or earlier, for a sentence that the second byte of an instruction raises no command line. The data sheet of November 1971 gives the rule and not that step.
- The chip count for a PDP-8-pattern processor in TTL.
- Whether integrated circuits needed a US export licence for Chile in 1972.
- A better source for 4004 shipments. One weak source says roughly 10,000 by the end of 1972, which would make 400 processors about 4 per cent of world output.
- Whether Eastern bloc credit could have bought Hungarian PDP-8 clones.
- What it takes to put a logic level onto a Chilean telex line and take one off: the parts, their price, and the line current in Chile. Intel's SIM4-01 does it for a Teletype with one transistor each way. A reed relay was priced on 28 December 2026 (section 10). The voltage of the exchange's battery is still not found.
- Prices for Intel's 3205 and 3404. None was found in the trade press of 1971 and 1972.
- The price of a crystal, of a supply for -10 volts, and of an etched board.
- The prices of the hand programmer's parts and of an ultraviolet lamp to erase a 1702.
- The make of the 400 teleprinters in store, which keyboard they have, and a Spanish type chart for them.
- An Intel document on the SIM4-01 dated before the phase 0 seal, and the date the board was first sold.
- What the parts marked 3003 and 3060 on the SIM4-01 drawing are.
- How Chile's telex lines were worked in 1971: two wires or four, and whether a machine printed its own typing.
- A 1702A sheet and a 4008 and 4009 sheet dated on or before the phase 2 release, for the library.
- What an empty PROM socket reads.
- Dated sources for the semiconductors in the programmer's lot: the MJE1092, MPS-U57, MPS-U07, 2N4920, 2N4923, 2N4917, 2N3073, 2N3722, 2N3642, the 1N3194, three zeners and the MV-10B.
- A fare between Santiago and San Francisco dated 1971. The page of the 1973 guide, read and not searched.
- A dated list of Chile's legal holidays for 1971 and 1972, and whether offices closed early on 24 and 31 December.
- A Spanish type chart for the Siemens T100, so that the harness can print the figures it now shows as unknown.
- The Siemens service manual, Ba T App 100, for a sentence on whether a shift received from the line moves the keyboard's lock. The description of 1964 names only her own two keys.
- What a T100 prints for a spoiled character.
- A sheet for a telegraph line relay of the period, with its coil's drive.
- The same four gatherings of 1972 read on the page and not from the machine's text. The numbers were read on 29 December 2026 (section 10, week 13).
- What Beer and Winn say of October 1972 and of March 1973, as additions to the two exams.
- Which of Ericsson's two ways of selecting a number Chile's telex subscribers had in 1971, the dial or the keyboard. The exchange allowed both. The lookup of 27 December 2026 found the system and not Chile's use of it (section 10). Still owed, by Christopher's word of 28 December 2026. Unread from the first lookup: Ericsson Review of 1962, 1973 and 1974, the White Book's Recommendation U.1, and the rest of the article on Spain's network.
- A price for the maker's listing of FOCAL, DEC-08-AJAE-LA. It is booked at $25 until one is found.

## 12. Register of known departures

Every rule names the departure from the period that it answers. Compromises are fine so long as it is known what is being done and why.

| Departure | The period fact | Why |
|---|---|---|
| The hardware cannot be bought | The historical squeeze was on credit. Cash sales continued. | The premise needs a reason to improvise. |
| Flores is the commissioning minister from the start | He was technical director of CORFO from 1970 and became a minister on 2 November 1972. | Christopher speaks as the minister. |
| The cast | The historical team was other people. | This is not the historical project. |
| A Cuban attaché advises | No link between Cuba and the Chilean project is known. Cuba did build a PDP-8-pattern computer in 1970. Between the two countries the witnesses now show three things: Datamation of December 1973 says, hedged, that three CID machines were given to Chilean universities in exchange for software; a later page says an early 201-B went to Chile as a gift; and a professor of the Universidad de Concepción visited Havana in 1972 and reported on it. All three are later than the gate of phase 0. Amended on Christopher's word of 27 December 2026. | It makes the build route available in Santiago. |
| Varsavsky visits | One study finds no contact between the historical project and his models. | The economist's seat needs an outside voice. |
| The mainframes are off-stage | The historical software ran on an IBM 360/50. | Two emulated architectures, not three. The only runnable OS/360 is also a year too late. |
| Stock SIMH stands for Santiago's copy | A home-built clone would differ in speed and detail. | No emulator of a clone exists. |
| The room's sector machine is a parallel core standing for a serial one | A PDP-8/S works one bit at a time: an 8-microsecond memory cycle and 36 microseconds an addition. Its handbook, 1966. Havana's machine was serial too, at 40. | Every usable emulator is a PDP-8/E, a parallel machine with a 1.2-microsecond cycle, and none models an 8/S. What an 8/S did not have is refused, from `outside/catalogue/sector.toml`. Its speed is held by account and not by slowing: each run is priced from a count of its instructions at the handbook's times. Section 10. Ruled by Christopher on 22 December 2026. |
| The factory node is wired by us | No such machine existed. | It is the thing being imagined. The three guards answer this. |
| 400 processors reach Santiago | Supply in 1972 was small and the route is personal. | It is the core premise. The suitcase draw keeps it honest. |
| The economy is synthetic | Real plants reported real figures. | There is no data. |
| The dice | History was not rolled. | Constraint is the point. |
| The harness, git and the tests | None existed. | The tests are from the future. The code is not. |
| Prices | Many are estimates. | Period price lists have not all been found. |
| The line is two logic levels | A teleprinter line is a current loop. | No model of the line's electrics is pinned. The interface is a lookup owed. |
| The far teleprinter is a perfect receiver | A teleprinter is a mechanism with its own speed and its own margin. | The pinned emulator offers a serial receiver, not a mechanism. |
| The board is taken as given | A 4004 needs a clock in two phases, a reset, two supplies, and logic to put PROMs on its bus. Each is parts, a price, and something that can fail. | The pinned emulator offers a processor, a clock rate and an address map, not a board. Under this entry: the clock, the reset, the supplies and the bus logic. They are counted on paper in section 10 and priced in section 7, and the part draw covers them. They are not modelled. |

| A later notice speaks for an earlier week | In week 1 nobody could read a notice printed in week 9. | The library is fixed when a phase opens, with the gate as its horizon. So a document dated inside the phase may speak for a part that was on sale in the current week. It may not bring a part forward: each catalogue entry has a first week on sale, and the catalogue refuses the part before it. |
| Every byte takes | A cell of a 1702 may fail to program, and a PROM may have to be erased and burned again. | The pinned emulator has a program store that is simply loaded. Burning is charged in hours by the byte, with reading back inside the rate. No byte is drawn as failing. |
| Thinking that draws nothing is free | A man at a bench spends hours on what he never draws. | Design is charged by the package or stage drawn, because a drawing can be counted. Working a margin out, reading a data sheet and looking at a machine cost no hours. |
| The poster carries a record of its making | A silkscreen poster of 1972 carried no such record, and none existed. | `inside/cultural-artefacts/la-cinta.svg` is kept as the tool delivered it, with its embedded content-credentials manifest. The manifest is not stripped. It is the one thing under `inside/` that names anything outside the seal. |
| Emilia at the machine is played | A worker at a teleprinter is a person. She does not know of any emulation, and she does not choose her slips. | She is played by a fresh agent. She knows the machine is emulated, and her slips are chosen. The rule stands with these limits. Ruled by Christopher on 22 December 2026. |
| The team worked through weeks 1 to 5 | 8 December 1971 was a feast, and Santiago province was an emergency zone from 2 to 9 December. La Nación, 10 December 1971. | The feast rules begin with week 6, and weeks already charged stand. Ruled by Christopher on 21 December 2026. |
| Any hand may key the plant's number, and the receipt can be typed at the plant | A telex subscriber was known by an answerback that the exchange called for and the far machine gave without a hand. CCITT F.60. | The node cannot tell one hand from another, and it has no answerback. The card's copy at the sector is the check. Accepted for the pilot by Flores on 27 December 2026, as two points of Peter's list. |
| The stand-in does not skip at 6101 | An 8/S has a parity bit in every word. SMP, 6101, skips when there is no parity error, and CMP, 6104, clears the flag. Users Handbook F-85/S, page 29. | Open SIMH's PDP-8 has no memory parity. To it 6101 does nothing and 6104 does nothing. The record does not refuse them, since an 8/S obeys them: ruled by Christopher on 27 December 2026. A program that jumps after SMP goes the wrong way here. FOCAL does not. |
| A sitter sees the true date and an address | A worker at a teleprinter in December 1971 sees neither. | The tool that starts a separate session puts the day's date and the account's address of electronic mail into its context, with the folder's path and the model's name. The room found no way to take them out. Neither says anything of the machine. Christopher ruled on 27 December 2026 that her word counts with them there. |
| A sitter is a separate session | Rule 10 first had her played by an agent the room started inside its own session. | By way A she is started apart, in an empty folder, with her keyboard as her only tools, and everything she was given is read back. Ruled by Christopher on 27 December 2026. |
| ODEPLAN's industrial codes stand for the table's rows | The 1962 table has 54 rows of its own, of which 20 are manufacturing. Sebastián keeps it and would name its rows. | The list of the table's rows was not found. The codes 20 to 39 are from Nueva Economía no. 2, a witness. They stand until the table is found. Ruled by Christopher on 27 December 2026. |
| Sebastián knows the social area from a later list | No list of the state's plants dated 1971 is on the library shelf. | His page rests on a list of 20 March 1972, a witness. On Christopher's proposal of 27 December 2026 a later document may speak for what a man knew that week from his own office. |
| Quintana's letter: the planes came from Japan | No source names a maker or a country for Havana's memory planes. | Invented. Settled by Christopher on 27 December 2026, with the eight entries after this one. |
| Quintana's letter: no price for a memory apart from the machine | The witnesses give only a total for the first machine, and two figures for it. | Invented. He gives the range, fifteen to twenty thousand dollars. |
| Quintana's letter: Havana orders one set of planes for Santiago with its own next order | No source has Havana supplying anything to Chile's project. | Invented. He cannot say when the order goes, and says to ask him at the gate. It decides the sector machine's memory. |
| Quintana's letter: Havana can show how the block is stacked and the amplifier set up | None. | Invented. |
| Quintana's letter: he never saw the maker's eight-channel tape at the centre | The witnesses have Havana's tape as five-unit throughout. That no eight-channel tape was there is a step from that. | Invented. |
| Quintana's letter: the drawings of the later machine exist at the centre, do not leave it, and may be read there by one of Santiago's people | No source says where any drawing was held. | Invented. |
| Quintana's letter: the road to Japan cannot carry Santiago's parts | The witnesses describe one journey of 1969. None says whether it was made again. | Invented. "A journey of a few men with hand cases and one friend at the embassy, not a road." |
| Quintana's letter: about a dozen people made the first machine | The witnesses name about a dozen by their work and list fifty-eight in all. | Invented as a count. |
| Quintana's letter: two questions left unanswered | Peter asked how long the second machine took. Nobody asked how it was paid. | Not found, and not invented. He says he does not answer the first on paper. The second is left out. |
| Her machine on a dead loop prints nothing, and its carriage stays | The description says how a no-current step starts the receiver and how current stops it. It has no sentence for a loop with no current, and does not say whether sign 32 moves the carriage. | On a dead loop the carriage stays where it was and nothing prints. It rests on no document. Ruled by Christopher on 27 December 2026. |
| Accumulators are found in Santiago | La Nación has a battery factory in Santiago in December 1971 and Helvetia's batteries going to distributors until early 1972. No source gives a voltage, a price, or one on sale over a counter in January 1972. From March 1972 the paper has them short and overpriced. | That two six-cell accumulators of 12 volts can be had for a node, in escudos, rests on Flores's word of 27 December 2026. |
| The question goes to "the telephone company" | The telex service was Correos y Telégrafos's, and ENTEL carried it between towns. La Nación, 23 August 1971. | Flores said it loosely, by his own word of 27 December 2026. Marcela takes the page to whoever runs the telex. |
| The Telégrafo's answer: who writes it | None. No engineer of the Telégrafo is in any source for this. | Invented. An engineer of the Telégrafo del Estado, to whom Marcela was sent on from the telephone company. He is not named and is not in the cast. Ruled by Christopher on 27 December 2026, as are the nine rows below. |
| The Telégrafo's answer: the short-wave link to Punta Arenas sometimes loses or changes a character, and on some days is down for hours | ENTEL's map of April 1971 has short wave to Punta Arenas. No source says how the link behaved. | Invented. It is what short wave does. |
| The Telégrafo's answer: no list of subscribers among the other sixteen mills | No telex directory and no number for any of the twenty was found. | Invented. His office does not have the firms' names to hand, most mills are not subscribers, and the textile committee must ask each firm. The room's own list was struck. |
| The Telégrafo's answer: Rayón Said is the plant at Maipú, and Hirmas is the first plant | The notice of 20 January 1972 names the firms and not the plants. | Invented. |
| The Telégrafo's answer: the store is the Telégrafo's stock, four or five hundred machines, with teleconectadores, and one can be had as the machine was | The tender of 1963 bought 849 teleprinters and 741 teleconectadores for Correos y Telégrafos. Two witnesses have about 400 and about 500 in store, one of them at ENTEL. | Invented as to whose it is and what it holds. It corrects "the ENTEL store" in this document and in Peter's papers, which stand as written. |
| The Telégrafo's answer: the exchange gives the line current. About five milliamperes while nobody calls, forty in a call, turned round when the far end answers, and a break of a second or two clears | Found for a German network, in a Lorenz book of 1961. No Chilean figure for the current, the voltage or the wires was found. | Invented for Chile. He says it is how the machines were built to work, and that Peter may bring his meter to the Santiago exchange and measure it. It decides sheets 3 and 4. |
| The Telégrafo's answer: nothing of a subscriber's own is joined to the line until the Telégrafo has passed it | No Chilean rule was found. | Invented. He will come and see the node on the bench. |
| The Telégrafo's answer: the node's own voltage may not stand on the line | None. It follows the German practice, where the exchange feeds the line. | Invented. The box must work as a contact in the Telégrafo's loop. |
| The Telégrafo's answer: a monthly rent in escudos, and each call by its length | No tariff was found. | Invented. No figure is given. |
| The Telégrafo's answer: a new subscriber waits some weeks in a town with an exchange, and months in a town without one | La Nación of 19 December 1970 has Curicó joined eleven months after the network opened. | Invented. |
| The Telégrafo's answer says nothing of whose pair of wires runs from a plant to its exchange | No source says. | The room's invented line was struck. He does not say. |
| CORFO's telex to four mills is Flores's own act | La Nación of 20 January 1972, page 4, has it as CORFO's, installed by ENTEL and Correos de Chile. | In the fiction it is the interim state made real, a teleprinter and a line before there is a node. Ruled by Christopher on 27 December 2026. |
| The pilot sector was chosen before CORFO's telex was found | The notice is of 20 January 1972. Textiles and the twenty plants were ruled on 27 December 2026, before the room had read it. | So the fit between the pilot and the four mills was found, not designed. The four are now the pilot's first plants. |
| The 8/S maintenance manual costs $50.00 | The only price found is in the maker's publications index of July 1972, a witness. | Peter is charged a price that no document of 1971 gives. The index is six months later than his order. |
| The Telégrafo's answer: the teleconectador belongs to the service | The tender bought 741 for Correos y Telégrafos. No source says who owned the one at a subscriber's machine. | Invented. Ruled by Christopher on 27 December 2026, as one clause added to the answer. |
| One of Armando's engineers goes to Havana for three weeks and reads the drawings of the memory | No source has anyone from Chile's project at the centre in Havana. | Ruled by Flores on 27 December 2026. He is not named and is not in the cast. What he brings back is drafted outside the seal and settled line by line. |
| The man who builds the second node is a separate session of the model that drew the sheets | Armando's people were to be other hands. | Way A gives it a fresh memory and not another head. Its questions are a floor. Section 10, week 10. |
| Correction to the row above: the first builder was a session of another model than the one that drew the sheets | The record of the sitting names its model, and the commits of the sheets name theirs. | The room had not read its record. The row stands as written. The second builder is a third model. Neither is a hand at a bench. Section 10, week 11. |
| The room's second node is the first under another name | Armando's rule asks that other hands build a node from the sheets, and that it run. | The room's wiring holds seven facts and takes the board as given, so a second wiring file would be the first again. The room cannot test a hand. Two sitters' papers are compared net by net in its place. Ruled by Christopher on 28 December 2026. |
| The seventh 100 pF capacitor and the ten added discs of Peter's own node are what Peter says they are | Sheet 1 draws seven and counts five, order 1 brought six, and no paper places the ten discs. Nothing in the room holds them. | The board is taken as given, so it rests on his word. Ruled by Christopher on 28 December 2026. |
| Havana answers Flores: Santiago's man may copy the memory's circuits by hand, the drivers and the amplifier, and carry his notebook home, and the drawings of the machine's logic stay at the centre | No source has any such letter, or anyone from Chile's project at the centre. | Invented. Ruled by Flores on 28 December 2026. |
| The Telégrafo's answer: the subscriber presses the calling key, the exchange prints GA, and the number is typed on the keyboard. The teleconectador has a calling key and a clearing key, and a dial on some lines only | Found for the exchange's maker: Ericsson Review, volume 45, 1968, number 1, pages 6, 7 and 12, and volume 44, 1967, number 2, pages 70 and 76, read by the room on the Internet Archive's captures of 25 March 2016. No source says how a Chilean subscriber selected. Siemens' instructions of 1965 show a dial. | Inferred for Chile from the maker of its exchanges. Ruled by Christopher on 28 December 2026. It replaces the dial. The clearing key is not named on the maker's pages read. |
| The Telégrafo's answer: five milliamperes at rest and forty in a call | Found for a German network, and now for the maker: the same volume 45, page 12. | Still not Chile's. The maker's page does not have the reversal where the answer has it: section 10, week 11, and section 13. |
| The Telégrafo's answer: the exchange turns the current round about 0.4 seconds after the calling key, which starts the caller's motor, and then prints GA. A call that is through is told in print: the time, and then the called machine's answer-back. The time is printed on both machines | Found for the maker: the same volume 45, page 12. The German book has the reversal when the far end answers. | Inferred for Chile. One maker throughout. Ruled by Christopher on 28 December 2026. "On both machines" is the room's sentence from the same page, and waits for his word. |
| The Telégrafo's answer: a call that fails prints the time and one of OCC, NC, NA, ABS, DER and NP | Found for the maker: the same volume 45, page 7, with a meaning for each. | Inferred for Chile. Ruled by Christopher on the same day. |
| The Telégrafo's answer: a break of 400 to 600 milliseconds is the end of the call | Found for the maker: the same volume 45, page 10, as the time in which the exchange knows a clearing. | Inferred for Chile. Ruled by Christopher on the same day. It replaces one or two seconds, which was the German network's. |
| The Telégrafo's answer has no lamp | Siemens' instructions of 1965 have a lamp in each key. The maker's pages read have none. | Struck by Christopher on the same day. One maker throughout. |
| The shelf's scans come from the archive's mirror | The archive at bitsavers.org refuses an automated reader, and refused its own front page on 28 December 2026. | Another holder's copy, on the footing of the Internet Archive's. The archive names the mirror on its front page, read in the Archive's capture of 2 January 2025. Ruled by Christopher on 28 December 2026. |
| The 4002s of order 2 are all 4002-1 | The maker made two kinds, and the kind decides which chip number a RAM answers to. No invoice exists. | Christopher's word of 28 December 2026. Nothing in the room holds a marking. |
| The second node was finished on Friday 28 January and its clock set in two sittings | A hand builds a node, and a clock is set on an oscilloscope. | The room has one model of the node and none of a hand or a clock driver. It rests on the building rate ruled for Armando's man and on Peter's word, under the board taken as given. |
| The pages as built give no figure for the clock's trimmers | A builder would measure them and write the figure down. | Nothing in the room holds one, and the room would not invent it in Peter's hand. Open in section 13. |
| What Peter struck as "what a call would bring" came from her keyboard | A call brings the time and the question from the exchange, and the answer-back from her machine's own drum, on the Telégrafo's current. | There is no exchange and no teleconectador in the room. The characters are those of the Telégrafo's letter, which are themselves found for the maker and inferred for Chile. |
| The mills that send by hand are the room's | Four real mills had lines to CORFO. Their output is not found. | Spike 6. Levels, habits and numbers are the room's own, drawn from a seed. No figure is any mill's. Six working days are assumed. |
| The twenty mills of the balance rehearsal are the room's | Twenty real plants are named in the pilot's sector. Their capacities and norms are not found. | A rehearsal. Capacities and yarn for a metre are drawn from a seed. |
| At the exchange the open pair shows 120 volts and one wire is at earth | No source on the shelf gives the volts on a Chilean subscriber's pair. | Invented. Ruled by Christopher on 28 December 2026. Peter measures it and does not read it. |
| The teleconectador has a local key, and with it down the unit holds the line and the far end sees nothing | No description of the Chilean unit is on the shelf. | Invented. Ruled the same day. It puts the node between the unit and her machine. |
| The exchange prints the time as 09.11, and an answer-back is the number and then the name in letters | CCITT F.60 gives an answer-back twenty characters. The order within it is each administration's. No Chilean answer-back of 1972 has been read. | Invented. Ruled the same day. Peter's claim that the line costs no byte rests on it. |
| The Telégrafo's engineer cannot close a line to every caller but one, and will ask Sweden | Not found. | Invented. Ruled the same day. When Sweden answers may be drawn, and what it says is Christopher's. |
| The Telégrafo rents a relay of its own and its man fits it, and its drive is on its label | No Chilean tariff or relay sheet is on the shelf. A catalogue of 1971 gave a price and a contact rating for one polar relay and no figure for its coil. | Invented. Ruled the same day. Peter reads the label when the relay comes. |
| The engineer does not pass the box this month, and wants a drawing and a second visit no sooner than week 14 | Not found. | Invented. Ruled the same day. No draw decides what a person says. |
| The mills send nine items, and three are stocks | The pilot's six came from Sebastián's list. No source has what a Chilean mill reported each day in 1972. | Ruled by Flores on 28 December 2026. The units of items 3 to 9 are Peter's proposal, and asked. |
| A mill's size is bounded by Sumar's cotton plant as planned for 1973, 70,800 metres a working day | La Nación, January 1973: 21,600,000 metres in the year. The other printed figures for cloth have no scope that can be said. | The one figure whose scope is on file. It is a plan, and a year later than the weeks it bounds. |
| The mills' other ranges: the norms, the fuel and power for a metre, the lorry three days in ten, the opening stocks, and every habit of shading, forgetting, lateness and slips | No source. | The room's own. Ruled to stand by Christopher on 28 December 2026. The score's floor keeps them from being charged to the system. |
| The mills work six days and send on each | Not found for 1972. | The room's. Ruled to stand the same day. |
| The clerk makes a week's sheet at one sitting | The minister has a sheet each morning. | Ruled by Christopher the same day: one sitting a week. A row cannot be late by a day in the score, only by a week. |
| In the teleconectador's own loop, with the local key down, the meter shows 40 milliamperes, and 120 volts across the loop when it is open. The unit takes it from the mains, and with the mains off that loop is dead | No description of the unit is on the shelf, and nothing gives its volts or its current. Siemens gives 40 mA and 120 volts for the machine it feeds: description of December 1964, page 7. | Invented, on the machine's own figures. Ruled by Christopher on 29 December 2026. Sheet 3 is drawn again on it. |
| Plants 101 to 104 are Sebastián's numbering | Nobody inside the seal had numbered a plant. The numbers were the room's, in `outside/economy/mills.toml`. | Taken inside the seal as his, by Christopher's word of 29 December 2026: 101 Fabrilana, 102 Textil Progreso, 103 Rayón Said at Maipú, 104 Algodones Hirmas, the first plant. |
| The Telégrafo's relay is due in week 15 and Sweden's answer in week 18 | Not found. | Christopher's word of 29 December 2026. Each is rolled for lateness in the request of the week it is due. What each says is his. |
| No mill of the twenty weaves 75,000 metres in a working day, and none holds more than about forty working days of fibre | The plan printed for one mill gives 70,800 metres. Nothing is found for a mill's store. | The first is the room's bound on its own mills. The second is invented. Sebastián's check of the units rests on both. |
| Each mill's row goes back to it each morning, and no mill answers it | Ruled by Flores on 29 December 2026: the row goes back before anybody acts on it. | A departure for this turn, by Christopher's word of the same day. The room's mills are written once a turn and read nothing, and the clerk sits once a week. Whether a mill could read the rows of the turn before is for the gate. |
| In the paper of 7 to 19 February the mills send both stocks every day | The ruling of 29 December 2026: a stock is sent only on a day it was counted. | The paper was made before the ruling. Christopher ruled the same day that it stands as made. From the next turn the mills count every Saturday, and on other days by a habit drawn from the seed. |
| A mill's count of its store is the true stock, to the kilogram | Not found. A store counted by hand does not agree with its book. | The room's truth has no error of counting. A reader can divide a mill's norm out of a week of its paper. Found on the first sheet, 29 December 2026. |
| Nothing done on a sheet reaches a mill | Flores reads the sheet to send a lorry. | A lorry comes by the seed. The paper is written once a turn, before any sheet. A mill shown short of fuel on one sheet stopped on the next. |
| A bare teleprinter, for trying the card, is the room's node with a program of the room's own that goes nowhere | A teleprinter on a closed loop prints its own keys. | The harness has no machine without a node. There is no exchange in it: the calling key, GA, the number and the clearing key are not tried. |
| The seed that made the mills' paper of 7 to 19 February is lost, and that fortnight is never scored | The rule of the score: the sheets since the last gate are scored against the mills' truth. | Christopher lost the seed. The paper and the two sheets stand, and the gate out of phase 0 was taken without a score. Ruled by him on 29 December 2026. |
| From 21 February a mill's levels are worked from its own paper and written down by the room | The mills were drawn whole from a seed, so that nobody chose which one shades. | The old seed is lost. A shade in the fortnight's paper is now in the mill's level as truth. Only habits are drawn. Ruled by Christopher on 29 December 2026. |
| The mills answer their rows on the Monday after, all at once | The card: the row goes back each morning. | Christopher runs the mills once a week. A mill that answers catches every difference and never slips in its answer. |
| The truth obeys a standing order by what a faithful copy of the paper would show | Flores's order: when a sheet shows a mill under two days. | The week's paper is written before the clerk reads it. A figure she loses stops no lorry, and one she makes up calls none. |
| A lorry asked for under a standing order always comes, that day or the next, with four to six days' load | Not found. | Invented by the room. Nobody ruled it. Phase 1's odds have nothing for a lorry that cannot be had. |
| A store loses up to three parts in a hundred of what it handles, and a count is off by up to one part in a hundred of the store | Not found. | Invented ranges, for Christopher's ruling of 29 December 2026 that a count differs from the book. |
| The engineer was let take no photograph in Havana, and drew | Not found. | Invented. Ruled by Christopher on 29 December 2026, as are the eleven rows below. |
| He copied the drivers' selection whole but for the transformers, which are wound at the centre to a sheet he was not shown | Not found. | Invented. |
| Every part of the memory's electronics carries a Japanese number, and he wrote its ratings beside it | The parts were bought in Japan: found, in witnesses. No source names a part. | Invented, a step from the witnesses. No type number is given. |
| He brought a timing drawing of the currents | No source has a waveform. | Invented. No figure is put on it. |
| The drivers' current is not corrected for heat, and the room is cooled | Not found. | Invented. |
| The sense amplifier is of transistors, and he copied it whole with values | One man designed it and the signal is fifty millivolts: found, in a witness. | Invented. |
| Havana's planes have three wires, with sense and inhibit on one | Not found. No source says three or four. | Invented. |
| The amplifier's setting-up is in writing, two pages in the designer's hand | Not found. | Invented. |
| A plane's frame carries a type mark and no maker's name, and the centre has the plane's sheet, of which he copied the English whole | Not found. The room names no maker. | Invented. |
| He carried home one dead plane | Not found. | Invented. |
| A block is stacked in four days by two assemblers, with soldered joints edge to edge and a meter on each plane. A broken plane is not mended. A new memory is run for days on patterns. Havana's mains are not Santiago's | Eighteen machines had been built by early 1972: found. No source describes the stacking, the patterns or the supply. | Invented. The lines stand as drafted. |
| Havana's memories have given less trouble than the teleprinters | Not found. | Invented. |
| The engineer's answers to Armando's test: the drivers yes, once each part is matched. The amplifier not yet. The stack no | Not found. | Invented. |
| Havana's order goes in April. Thirteen planes come to Santiago no sooner than August, for $2,000 in Havana by 31 March, with a wound set of transformers, an assembler and the amplifier's designer for a fortnight | Not found. | Invented. Said by Flores for Quintana at the gate, 29 December 2026. |

The entries for the poster, for the later notice, for the byte that takes and for thinking were ruled by Christopher on 20 December 2026. The entries for the line and for the far teleprinter were accepted by him on the same day. The entry for the board was ruled by him on the same day, as one umbrella over the clock, the reset, the supplies and the bus logic.

## 13. Open decisions

- What the project is called inside the fiction.
- The release tags, and the technical seal for phases 1 and 2 (section 3).
- The delegate's rule (section 2).
- How much Soviet work the team knows, and who carries it.
- The two voices, apart from the settled lines (section 4).
- Programmer hours in the ledger (section 7).
- The message format beyond the first program (section 5).
- Whether the turn in figures comes back for the pilot, behind a check of form. Flores has asked and not ruled (section 5).
- The sector machine for thirty plants. `inside/sector-machine.txt`. The memory waits for Quintana.
- Whether Jones's emulator stands beside Open SIMH as a second core. A copy is kept. Nothing runs it (section 10).
- The family of goods for phase 2.
- The name of the tag for phase 0. Christopher gave his word for the tag on 29 December 2026. The names in section 3 are still proposed, and the room cuts no tag under a name that is not settled.
- A number for request 0017, week 15.
- Whether Flores's $12,000 for the pilot is before the purse's tenth or after it. The ledger carries $10,800.
- Whether the $59.57 left of phase 0's allowance carries into the pilot's sum.
- Whether a price printed in a document dated inside phase 1 holds before the document's date. The room takes it as a part's first week is taken: from the document's date and not before. The 1702 at $58 is dated 13 April 1972.
- Whether the gate's feast closes the clerk's desk and the committee's telephone, or only Peter's bench and desk. The room's mills and the standing order work every Monday to Saturday.
- When the four assemblies' answer to Marcela is due, so that its die goes into that week's request.
- Whether Emilia's seventh card goes to the mills on Monday 21 February untried, or a sitter tries it first.
- Flores's rulings on Peter's page: lot (a) or lot (b) for the sector machine, the four blanks as third PROMs, and each refusal of Quintana's and Beer's. `inside/minister-after-the-gate.txt`.
- Admission of the 7474 or 7476, the 7410, the 7420 and the 7430, on Peter's asking. No price for any has been read.
- Her wishes W4 to W6: a row printed with its item numbers, a wrong plant number, and whether a mended day gets a new row.
- Six invented lines of the Havana draft that were not ruled (section 10).
- Whether a lorry asked for under a standing order always comes, and what it carries.
- Whether the mills are run each morning with that morning's sheet. Run once a week, the sheet has no consequence in the truth inside the week (`outside/economy/design.md`).
- The second step of FOUNDING put in order: each settled line stated once, in the section it belongs to, with a later line taking the place of the one it overtakes. It is a rewrite, and Christopher reads it as a diff.

## 14. What was checked

Checked by search on 20 December 2026. Where sources disagree, both are given.

| Claim | Finding |
|---|---|
| 4004 launch | Announced 15 November 1971 in Electronic News. Shipping date disputed: July 1971 or December 1971. |
| 4004 price | $100 for one and $30 in hundreds in January 1972. See MCS-4 prices below. One later account gives $60 by September 1972 and names no source. Some sources give $200 at introduction. |
| 4004 limits | 4 KB of program, 640 bytes of data, a 10.8 microsecond instruction cycle, no interrupts. |
| 4002 | 40 bytes. |
| 4008 and 4009 | Fourth quarter of 1972. They attach standard PROMs without TTL glue. |
| 1702 and 1702A | The technology was shown in February 1971. The 1702 is dated 1971 and the 1702A the fourth quarter of 1972. One builder recalls about $35 a PROM a year or two later. |
| 8008 | April 1972, $120. |
| Intel's own tools | A cross-assembler and simulator in FORTRAN IV, and an assembler held in four PROMs. Dated in 1973 documents; first availability not established. |
| Telex | 50 baud, five-bit code, about 6.67 characters a second. |
| Teleprinters in Chile | 400 or 500 unused machines, depending on the source. Medina gives 400, in store at ENTEL, and names no make. Library, read on the page: La Nación of 4 July 1963 has the tender for Correos y Telégrafos, 849 teleprinters and 741 teleconectadores, and La Nación of 23 August 1971 has the teleprinters awarded to Siemens and the exchanges to L M Ericsson. Witness: a tender of 1980 names the Siemens T 100. |
| Where telex was | Library, read on the page: La Nación, 30 January 1970, page 1, names twenty towns with an exchange. La Nación, 23 August 1971: Correos y Telégrafos runs the service and ENTEL carries it. La Nación, 20 January 1972, page 4: CORFO joined by telex to four textile firms. |
| The 4002 keeps its contents by the clock | Library, read on the page: MCS-4 data sheet, November 1971, page 2. "Internal refresh circuitry maintains data levels in the cells." To clear it fully RESET is held for 32 memory cycles. |
| Accumulators in Santiago | Library, read on the page: La Nación, 11 December 1971, a battery factory in Santiago, and 15 March 1972, page 1, Helvetia's batteries requisitioned. No voltage and no price. |
| A courier's fare | No fare for 1971 was found. Witness, from a search result only: a guide of 1973 has Santiago to San Francisco and back at $834 in economy. The trip is booked at $1,250. |
| Parts over a counter in Santiago | Library, by a search of La Nación for 1970 and 1971: an importer of radio spares, a customs auction of capacitors and resistors, and a maker of capacitors and potentiometers in Arica. No advertisement for resistors, capacitors or transistors over a counter was found, and no integrated circuit on sale. |
| Regulators in one package | Library: the LM309 in National's advertisement in Electronics, 25 October 1971, and the 723 in dealers' advertisements in Radio-Electronics, November 1971. Neither is admitted to the catalogue. |
| The two kinds of 4002 | Library, read on the page: MCS-4 data sheet, November 1971, page 4, figure 1. Four chips on a line are two 4002-1 and two 4002-2. |
| PDP-8/E | Announced July 1970 at $4,990. A stripped OEM version at $2,800 in lots of 100. Built almost entirely from standard TTL. |
| FOCAL | Ran on any 4K PDP-8 with a teletype. Floating point, six-digit output. |
| CID-201 | Havana, April 1970. PDP-8 pattern, 4,096 twelve-bit words, mostly Japanese components. |
| Eastern bloc | Hungary showed a PDP-8 clone in 1968. The IBM-compatible Ryad series reached serial production only in late 1972. |
| 1103 memory | $21 a chip in 1970, about $4 by 1973. |
| ODEPLAN's table | Published 1968, for the year 1962. Chile's first. |
| Material balances | Montias, 1959. Worked by successive rounds, with a decentralised reading. |
| Two-level planning | Kornai and Lipták, Econometrica, January 1965. |
| Glushkov's network | Proposed 1962. Funding refused 1 October 1970. |
| Reserves | About $378 million net at the 1970 election, about $40 million at the end of 1971. |
| Soviet credit | $98.5 million short-term and $162 million in supplier credit authorised 1971 to 1973. Little was drawn. |
| Beer | Arrived in Santiago on 4 November 1971. Met Allende on 12 November. $500 a day. |
| Flores | CORFO from 1970. Minister of Economy from 2 November 1972. |
| The historical mainframes | The state computing agency owned four and offered time on one, an IBM 360/50. |
| The historical operator | Figures went on a paper form to a typist secretary, who keyed them into the teletype. |
| The song | Ángel Parra, "Litany for a Computer and a Baby About to Be Born", June 1972. |
| Manchester | First undergraduate intake in computer science, October 1965. |
| Emulators | Cycle-accurate 4004 models exist. MAME emulates Intel's 4004 development system. SIMH's PDP-8 is stable. |
| 4004 cores | Seven were read on 20 December 2026, each from its own source and licence file. The table is in section 10. |
| The Busicom program | Recovered in November 2005. The listing at 4004.com says the binary is not a copyrighted work. The commentary is CC BY-NC-SA 2.5. MAME's driver carries the same five SHA-1s. |
| The telex line | A current loop. One source gives 40 mA for a German network. Another gives 60 mA for older machines. The figure for Chile is not known. Library: Siemens gives 40 mA and 120 volts for its Fernschreiber 100, in the description of December 1964. |
| PROMs on the 4004's bus | Witness. Intel's SIM4-01 holds 37 packages, 28 of them neither processor, RAM nor PROM. Read from the schematic in the MCS-4 Users Manual, February 1973, figure 19. The same manual says the 4008 and 4009 replace more than twelve packages. |
| An erased PROM | 1702: every bit 1, output high (library: Intel data sheet, September 1971). 1702A: every bit 0, output low (witness: Intel data catalogue, 1976). The two disagree because the parts differ. |
| The sense of a level | Library: the MCS-4 data sheet of November 1971 calls the more positive level 0. Witness: the Users Manual of February 1973, page 110, says the 4009 takes a high level as 1. |
| Programming a 1702 by hand | Library: the data sheet of September 1971 gives a switch-and-lamp programmer with its parts list, "approximately one hour" a PROM, and a tape format that Intel's 7600 programmer also takes in five-bit telex code. |
| How telex is worked | Library: CCITT Recommendation F.60, annex 1, in the White Book of 1968, volume II-B: + after each message, +? and a letter shift to give the turn, + twice to end. Witness: the 1988 edition, for answerback on figure-shift D. The Crypto Museum for the shared two-wire loop. Chilean practice was not found. |
| The telegraph code | In International Telegraph Alphabet No. 2 the digits are the figures of Q to P, + is the figure of Z, ? of B, and "who are you?" of D. Witness: the CCITT's own table in Recommendation S.1, text of 1993. Library: Teletype's handbook of 1965, Table 1, agrees on every letter, the digits, both shifts and ?. It is the American arrangement, and there the figure of Z is a quotation mark and the figure of D is $. Library, for the international arrangement: Siemens' description of the Fernschreiber 100, December 1964, figure 8, which agrees with the CCITT's table. |
| Five-track tape | Library: Teletype's Bulletin 215B of May 1971 gives the order across the tape as 1, 2, feed, 3, 4, 5. |
| The poster's tape | `inside/cultural-artefacts/la-cinta.svg`, checked by the room and not changed. As first checked it had twenty rows and no space before +. Christopher's later copy has twenty-one rows, every one a right code: ESCRIBE LO QUE ES, a space, a figure shift, then + and ?. The + holds on the international arrangement, which is the one on the Siemens chart of 1964. The feed holes are between tracks 2 and 3, as the bulletin has them. |
| MCS-4 prices | EDN, 15 January 1972: the 4004 at $100 for one and $30 in hundreds, the 4002 at $50 and $15, the 4001 at $60 and $18 before mask charges. Electronic Design, 20 January 1972, agrees at the 100 level. The $60 for one 4004 is the price in Intel's list of May 1973. |
| 1702 price | Electronics, 25 October 1971: "$160 to $200 depending on model and quantity". Electronic Design, 13 April 1972: cut from $160 to $58 in hundreds. The earlier $35 was a recollection from later years. |
| 4008, 4009 and 1702A prices | Intel's list of May 1973: $15 each for the pair and $40 for the 1702A, in hundreds. The 1702A was announced at $45 in January 1973. No 1972 price was found. |
| TTL prices | Allied's catalogue for 1972, plastic, 100 to 999: 7400, 7402 and 7403 at 48 cents, 7404 at 59, 7475 at $1.70, 7493 at $1.90, 7442 at $2.10. Mail-order dealers in Radio-Electronics from November 1971 are cheaper. No price was found for Intel's 3205 or 3404. |
| TTL on sale by November 1971 | Texas Instruments' catalogue of 1971 lists the 7442, 7475, 7493, 74121, 74123, 74153 and 74164. Dealers advertise the 7442, 7475 and 7493 in Radio-Electronics that month. |
| The SIM4-01 | First named in an Intel advertisement in Electronics, 25 September 1972. No period price was found. The first Users Manual is said to be March 1972, from a library record that was not opened. |
| The PDP-8/S from its maintenance manual | Library: F-87S, fifth edition, October 1970. Serial throughout, separate clocks for processor and memory, six panels of forty cards, drawings "complete for the standard computer". Read by the room on pages 1-1, 1-2 and 3-1. The count of 197 cards is a lookup's, from the slot chart. |
| Five units on the maker's teleprinter card | Library: the same manual, drawing A-59, card W707: a link marked "REMOVE FOR 5 BIT". Read by the room on the image. |
| The price of the 8/S maintenance manual | Witness: the maker's publications index of July 1972, $50.00. No price of 1971 was found. |
| How a subscriber selects on Ericsson's telex exchange | Library: Ericsson Review, volume 45, 1968, number 1, pages 6, 7 and 12, and volume 44, 1967, number 2, pages 70 and 76. Keyboard selection is "the normal procedure", GA is printed, and a dial is possible line by line. Read by the room on the image, from the Internet Archive's captures of 25 March 2016 of ericssonhistory.com. Nothing says which Chile had. |
| The currents on Ericsson's subscriber line | Library: the same volume 45, page 12. About 5 mA free and 40 mA in a call. The polarity is reversed at the start of the call to start the motor, and on an incoming call. Read by the room on the image. |
| Ericsson's telex contract with Chile | Library: Ericsson Review, volume 42, 1965, number 4, page 140. 28 October 1965: 13 automatic terminal exchanges for 660 subscribers, 2 manual exchanges and 4 trunk exchanges of 500 lines. The tender of 1963 asked for 3 manual tables. Read by the room on the image, the page number in the text. |

### Main sources

- Eden Medina, Cybernetic Revolutionaries (MIT Press, 2011), and her 2006 article in the Journal of Latin American Studies.
- Intel's MCS-4 Users Manual, February 1973, and Intel's own history pages.
- Douglas Jones's PDP-8 pages at the University of Iowa.
- The bitsavers archive for DEC, Intel and IBM documents.
- Banco Central de Chile on the history of the national accounts.
- Declassified CIA memoranda on the Chilean economy, 1971 to 1972.
- Biblioteca del Congreso Nacional de Chile, biography of Fernando Flores.
- Evgeny Morozov, "The Planning Machine", The New Yorker.
- Wikipedia and EcuRed for the CID-201, telex and OGAS. These want a second source before anything rests on them.
- The Busicom 141-PF listing, release 1.0.1, at 4004.com, for the calculator's program, keyboard and printer.
- The MAME source at tag `mame0289`, for the pinned core and its Busicom machine.
- The Crypto Museum telex page, the piTelex project notes and a classiccmp list thread, for telex line currents and the shared loop. These want a better source before anything rests on them.
- Intel's data sheet for the 1601, 1701, 1602 and 1702, September 1971, and the 1702A sheet in Intel's 1976 data catalogue.
- Intel's MCS-4 data sheet, November 1971.
- CCITT Recommendation F.60, Operational provisions for the international telex service, 1988 edition.
- C.C.I.T.T. White Book, Volume VII, Mar del Plata 1968, published Geneva 1969: Recommendation U.1. From the ITU's history library.
- La Nación, Santiago, 10 December 1971 to 27 March 1972, as text taken from the scans. Single issues of 1962 to 1972 from the Universidad Diego Portales archive, read on the page, for telex and for accumulators.
- CCITT, White Book, volume II-B, Telegraph operation and tariffs, Mar del Plata 1968, published by the ITU in 1969, at the ITU's history library. The Red Book of 1960, the Blue Book of 1964 and the Green Book of 1972 are beside it.
- A classiccmp list thread on TTL prices in the 1970s. A recollection, not a price list.
- The trade press at bitsavers and worldradiohistory.com: EDN, Electronic Design, Electronics and Radio-Electronics, October 1971 to January 1973.
- Allied Electronics, 1972 Industrial Catalog No. 720, at bitsavers.
- Intel, Micro Computer System Pricing, May 1973, at the Computer History Museum. A witness.
- Texas Instruments, The Integrated Circuits Catalog for Design Engineers, first edition, 1971, at bitsavers.
- Teletype Corporation, Teletypewriter Fundamentals Handbook (Rexroad), 1965, and Bulletin 215B, the technical manual for its high speed tape punch, May 1971, both at bitsavers.
- CCITT Recommendation S.1, International Telegraph Alphabet No. 2, texts of 1988 and 1993, at itu.int. A witness.
- Arnold Greenberg, South America on $5 and $10 a Day, 1973, and Kane, South America A to Z, 1971, both at the Internet Archive on loan only. Search results, not pages read. The first is a witness.
- La Nación, Santiago, January 1970 to June 1972, at the Internet Archive. Found by a search.
- RCA Transistor Manual, Technical Series SC-12, 1966, at worldradiohistory.com.
- Siemens, Fernschreiber 100 Beschreibung, December 1964, and Teleprinter 100 Operating Instructions, March 1965, both at the Crypto Museum.
- Ericsson Review, volume 42, 1965, number 4, volume 44, 1967, number 2, and volume 45, 1968, number 1, in the Internet Archive's captures of 25 March 2016 of ericssonhistory.com. Ericsson's own site refused the room's lookup.
- La Nación, Santiago, 1964 to 1970, and El Cronista, 16 May 1980, in the press archive of the Universidad Diego Portales. Found by a search, and only the Siemens chart was read here.
