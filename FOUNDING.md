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

The history is in `LOG.md`. Until 29 December 2026 it stood here, one block for each spike and each week. On that day it was moved, on Christopher's word, in one commit that changed no rule: twenty-six blocks became twenty-six numbered entries, byte for byte. What a session must know of what ran and what was found is there, and the last four entries are read at the start of every session.

What stays here is every line of those blocks that carries a mark, in its own words, under its entry's number and title, with the sentence that led in to it and the lines that hang from it. Nothing was reworded, merged or struck. So a line here may be overtaken by a later line here or in another section: the later one governs, as it did when both stood in the diary. Stating each rule once, in the section it belongs to, is a rewrite and waits for Christopher's reading. It is in section 13.

Where another section says "section 10", it means the log's entry of that name. A new ruling is entered in the log and its marked line is added here under its entry.

### From entry 3. After spike 0: corrections and lookups

What this bears on:

- The message format is still **[open]**, apart from the end of her turn. +, +? and figure-shift D are marks a telex operator already knows. Whether the operator at a plant knows them is not known.

### From entry 4. After week 1: the order check, the draw, and week 2

- **[settled]** The teleprinter is a Siemens 100 with its cord and four-pin plug, a roll of paper, and the operating instructions the library holds. It has the narrow keyboard, with + on Z and ? on B. There is no remote control unit in the crate. Ruled by Christopher on 20 December 2026. The keyboard was first entered in section 12 as resting on no document. It now rests on the description of December 1964, and the entry is struck.

### From entry 7. Before week 4: admissions, the keyboard, and what the bench checks catch

- **[settled]** The three socket lines of order 1 and "lot: board and wire" are admitted. Their classes are in the record, and a person can read what the check cannot. The form rule binds from order 2. Ruled by Christopher on 21 December 2026.
- **[settled]** "lot: its parts" is admitted on the maker's circuit, under the rule proposed in section 3. Verified by reading: Intel's data sheet for the 1702 is dated September 1971 on its cover, and prints the programmer's circuit and its parts list, every semiconductor in the lot by type. Peter's sheet copies it from pages 13 to 17. September 1971 is before week 1.
- **[settled]** All five 4002s are the first kind, the 4002-1. Christopher's word, on 21 December 2026. Peter is told when the suitcase opens.
- **[settled]** One wall socket for the four-pin plug comes from the ENTEL store, and ten disc capacitors from the importer, both on the bench on the Monday of week 4. The capacitors are what the importer had, not a value Peter chose. Ruled by Flores on the same day.
- **[settled]** The bench machine's keyboard is as figure 7 shows: its own row of figures, the case lock, + on Z and ? on B, and small letters. It rests on the description of 1964. Ruled by Christopher on 21 December 2026.
- **[settled]** Peter's answer of week 3 was wrong through the room's error and costs him nothing. Ruled by Christopher on the same day.

### From entry 11. Week 6, after Emilia sat: the teleprinter, her lock, the 4001, the survey for spike 2 and the rulings of 22 December

The second round of 22 December.

- **[settled]** Peter's earlier papers stand as written, with his correction after them. Nothing already committed is amended. Trial 9's half hour is charged in full. Ruled by Christopher on 22 December 2026.
- **[settled]** If Flores's word is given in week 6, the milestone feast is taken at the start of week 7, and its die goes in that week's request. When week 6 closes the room pushes the request for week 7 and asks for the number. It does not open week 7. Ruled by Christopher on 27 December 2026.
- **[settled]** Quintana's answer is drafted by the room, outside the seal, before week 9, from what the library and the witnesses say of Havana's machine. Each line is marked as found, with its source, or as invented. Christopher settles it line by line, and only then does it go under `inside/`. Nothing of the draft reaches Peter first. Ruled by Christopher on the same day. Not begun.
- **[settled]** The dated scans of the handbooks go on the library shelf with their dates. Peter may read them from week 9 and not before. Until then his paper on the family stays marked as from memory. Ruled by Christopher on the same day. Not begun.
- **[settled]** Spike 2 pins Open SIMH by commit, as MAME is pinned. Before the pin a run must replay exactly, with no host clock and no live input. The build refuses the features of an 8/E that an 8/S did not have, taken from the maker's books. That the room's sector machine is a parallel core standing for a serial one is to be registered as a departure, with how its speed is held to a serial machine's. Ruled by Christopher on the same day. Not begun: nothing is pinned.

### From entry 16. Week 7, Tuesday to Friday: her word counts, the seventh card, the dead loop, and the papers placed

Ruled by Christopher on 27 December 2026, after he had read her context.

- **[settled]** Her word counts. The context holds her brief, the card, the seat and nothing of the project. What she could see that a worker could not is entered in section 12: the true date and an address of electronic mail.
- **[settled]** An interrupt on the serial machine is priced at the maintenance manual's 32.2 microseconds. The record already carried it.
- **[settled]** ODEPLAN's industrial codes stand for the table's manufacturing rows until the table is found. The lookup for the table's 54 rows stays owed. The departure is in section 12.
- **[settled]** Quintana's answer. Every line marked found stands as drafted, library or witness. Where two witnesses disagree he gives the range or leaves out the day. The invented lines are settled one by one and entered in section 12. The letter is in his voice, in Spanish, with a translation under it, dated 4 January 1972: `inside/letter-from-quintana.txt`. Peter reads it at the start of week 9, with the handbooks, and not before.
- **[settled]** The milestone feast is taken at the start of week 8: three days, and the die for more in that week's request.

### From entry 17. Week 8: the feast takes the week, the data sheet on the shelf, accumulators, and the line

Ruled by Christopher on 27 December 2026, with his throws for request 0005.

- **[settled]** The line of section 3 on a later document is settled.
- **[settled]** On a dead loop the carriage of her machine stays where it was and nothing prints. It rests on no document. It is entered in section 12.
- **[settled]** The room's one added line in Quintana's letter stands, and so does its date, 4 January 1972.
- **[settled]** The telephone company's answer is drafted outside the seal, from the library and the witnesses, with every line marked. Christopher settles it line by line before week 10, and nothing of it reaches Peter first.
- **[settled]** The slips of week 7 are noted and nothing is charged again.

### From entry 18. Week 9: the desk and the feast, the maker's books, the Telégrafo's answer, CORFO's telex, and the shelf at the mirror

Ruled by Christopher on 27 December 2026, with his throws for request 0006. His message was cut off in its fifteenth item, after the words "Move the thirty shelf records to the". The room took the item to end with the mirror, which was the question open in section 13. It took the stop from his two messages before: at a decision that is his, or when the week closes with the next request pushed. Anything he wrote after those words did not arrive.

- **[settled]** A feast closes the desk as well as the bench. No paper is dated in a week closed by a feast. Peter's page for Marcela is written on Monday 10 January, and the answer is on his desk at the start of week 11. It is in section 8.
- **[settled]** The answer on the line is written by an engineer of the Telégrafo del Estado, to whom Marcela was sent on. He is not named and is not added to the cast.
- **[settled]** Every line of the draft marked found or inferred stands as drafted. The invented lines are settled one by one. Each is in section 12.
- **[settled]** Where this document and Peter's papers say "the ENTEL store", they stand as written with a correction after them: the stock is the Telégrafo's.
- **[settled]** The answer is fitted to Peter's questions from the settled lines only. What they do not cover is answered "I do not know", or comes to Christopher first. It is in Spanish with a translation, dated for the start of week 11.
- **[settled]** CORFO's telex to the four mills is Flores's own act in the fiction. It is in section 5, on the calendar, and in section 12.

### From entry 19. Week 10: the suitcase whole, the street closed from Thursday, the model chosen, and the second node on paper

Ruled by Christopher on 27 December 2026, with his throws for request 0007. His message ended with its closing line, and the room saw it.

- **[settled]** What was lost from the message before: the lookup for Ericsson's telex exchange stays owed, how a subscriber selects a number and what the exchange prints back. Nothing else was lost. It is in section 11.
- **[settled]** Dialled stands, from Siemens' instructions. The keyed reading rests on a search excerpt and is left out until the page is read.
- **[settled]** The Telégrafo's answer stands as fitted, with one clause added: the teleconectador belongs to the service. It is added, in both languages.
- **[settled]** The second node is built to the sheets as they are. Peter learns of the line in week 11.
- **[settled]** The lines of sections 3 and 5 under review are settled on Flores's choice: the sector machine is built to the maker's plan from the maker's book. Havana built to the same plan from a booklet, and its machine is not copied.
- **[settled]** The engineer's report from Havana is drafted outside the seal before week 14, from the library and the witnesses, each line marked. Christopher settles it line by line.
- **[proposed]** The second node. Armando's people are played by a separate session, started by way A, with only sheets 1 to 5 and order 2's list. It writes the wiring it would make and every question it had to ask. The room builds the second node's wiring from that paper alone, as a second wiring file, and runs the bench checks and the accepted program on it. Every question asked, and every check that fails, is entered as what the sheets lack. Peter answers a question only when asked, at a quarter of an hour an answer. The building is charged at the ruled rate to Armando's people, not to Peter's forty hours. Christopher asked the room to say what is wrong with it first. That is below.

### From entry 20. Week 11: the closing ruled, the second builder's paper, the lookups' rule, and the Telégrafo's answer changed

The draw and the calendar.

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

The lookups' rule.

- **[settled]** A lookup names itself honestly. A request that is refused under an honest name is recorded as refused, and is not sent again under another name. Ruled by Christopher on 28 December 2026.
- **[settled]** The Internet Archive's copy is another source, a library's own copy, and stands. It is cited as the Archive's, with the date of its capture. Nothing fetched from it is committed. Ruled by Christopher on the same day.

The Telégrafo's answer, changed before Peter reads it.

- **[settled]** On these exchanges the subscriber presses the calling key, the exchange prints GA, and the number is typed on the keyboard. The teleconectador has a calling key and a clearing key. A dial is fitted on some lines only. Found for the exchange's maker, inferred for Chile: section 12. Ruled by Christopher on 28 December 2026, if the room's reading of the page bore it out. It did.

Ruled by Christopher later on 28 December 2026, on the room's stop. His message was seen whole. Nothing had followed item 28 of the one before.

- **[settled]** One maker throughout. The answer has the reversal as the maker has it: the exchange turns the current round about 0.4 seconds after the calling key, which starts the caller's motor, and then prints GA. A call that is through is told in print: the time, and then the called machine's answer-back.
- **[settled]** The answer gives what is printed when a call fails, as the maker has it: OCC, NC, NA, ABS, DER or NP, each after the time, with the page's meaning for each.
- **[settled]** The sentence about the lamp in the clearing key is struck. The answer has no lamp now.
- **[settled]** Each of these is found for the maker and inferred for Chile: section 12. The engineer's invitation to bring a meter to the Santiago exchange stays.
- **[settled]** Sonnet 5.6 stands as the second builder. Neither builder drew the sheets.
- **[settled]** The two missing RAM lines are the builder's slip and not the sheets'. The bridges of sheet 4 are a place the sheets can be read two ways, harmless as they stand. Peter names the diodes' arms on his page as built.
- **[settled]** The mirror stands as another holder's copy, on the Archive's footing.

### From entry 21. Week 11 closed: the turn of the game, the second node tried, and the room's work on the question

The turn. Christopher's message of 28 December 2026 was seen whole.

- **[settled]** Eleven weeks have gone on one worker at one machine. That work stands. It has not touched the question the project was founded on: whether cheap machines can see and then balance an economy. From here the weight goes on that question. Christopher's words, of 28 December 2026.
- **[settled]** From Monday 7 February 1972 the four mills joined to CORFO send their six items each day by teleprinter, by hand, in the pilot's form, from a card. A clerk of the textile committee makes the sheet. No node is needed for it. Emilia writes the card, and Peter checks that its form is the form his program takes. Ruled by Flores on the same day.
- **[settled]** Flores means to take the phase 0 gate at the end of week 14, Sunday 20 February 1972.
- **[settled]** The line. The four mills on their lines to CORFO first, with no byte changed. The Telégrafo's own relay if it gives one, two reed relays if not. The node is not floated on the pair. No word from the caller and no third PROM: the Telégrafo is asked whether a plant's line can be closed to every caller but one. Peter goes to the Santiago exchange with the meter in week 12, a teleconectador is on his bench that week, and sheet 3 waits for the visit.
- **[settled]** "The exchange prints the time on both machines" stands in the Telégrafo's answer. The 4002s of order 2 are all 4002-1. The mirror stands. Ruled by Christopher on the same day.

### From entry 22. Week 12: the exchange, nine items, the mills rebuilt for a held seed, and the clerk rehearsed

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

The clerk, rehearsed.

- Finding. Her own estimate is twenty-five minutes for a week of four mills. It is a judgement and not a measure. **[proposed]** The clerk's time is counted as her sittings at the node were: half a minute for each line read and a minute for each doubt. For four mills that is about two hours a week.

### From entry 23. Week 13 opens: the rulings of 29 December, a sitter with no report, the mills' paper that is not there, and the wrong day

Christopher answered the report that closed week 12 on 29 December 2026. His rulings are entered here and in sections 7, 8, 12 and 13. The week is 7 to 13 February 1972. It is open and not closed.

- **[settled]** Request 0014 has the number 345652 and request 0015 has 365613. Request 0011 has 322645 from before. The two for week 14 are not worked out until that week opens.
- **[settled]** The teleconectador's own loop shows 40 milliamperes and 120 volts, from the mains. A wrong day in the line of item 0 joins the mills' slips from the next turn's paper. The answers die is settled for phase 0. The relay is due in week 15 and Sweden's answer in week 18. The clerk's rate and the charge for a visit are settled. Plants 101 to 104 are Sebastián's numbering. Each is in section 7, 8 or 12.
- **[settled]** The engineer's report from Havana is heard at the gate, with Quintana in the room, and not before. The room drafts it outside the seal, each line marked. Christopher settles it at the gate.
- **[settled]** If a number is needed to reach CORFO, the Telégrafo's man writes it on each card at the machine. No telex number is invented.
- **[settled]** By Flores. The units stand, and Sebastián checks each against the largest mill. A stock is sent only on a day it was counted, and a sum is never sent as a count. Each mill counts its fibre and its fuel at least every Saturday. Between counts the sector keeps the sum, and the sheet shows which is which. The sheet has two marks: not due, and due and did not come. Each mill's row goes back to it each morning with its marks and the clerk's doubts. The card names the two offices that read.
- **[settled]** By Flores, held for the gate: what each figure is for and whether a mill is told; that no assembly agreed that ODEPLAN reads; the tenth item and the receipt's way. Peter draws sheet 3 again with the node in the unit's loop. He brings to the gate his gate page, the cost of a node that keeps a norm, and the bill for twenty.

### From entry 24. Week 13 closed: the paper found, the first sheet, the fourth card refused, and the second form

Christopher answered on 29 December 2026, a second time that day. His rulings are entered here and in sections 5, 8, 12 and 13.

- **[settled]** The mills' paper for 7 to 19 February is committed. The command had not been run before. The room fetched and found twelve days.
- **[settled]** The row goes back and the mills do not answer it: a departure for this turn. From the next turn the mills count their stocks every Saturday, and on other days by a habit drawn from the seed. One sitter tries the fourth card. The crowd lookup was right to send, and its seven weeks go to the gate. Request 0016 waits for the gate with request 0013.
- **[settled]** By Flores. From Monday 21 February item 6 is fibre used, and electricity leaves the daily form. Until then no sum of fibre is in force. A figure that will not fit six moves the unit up for every mill, and 999999 is never sent. Sheet 3 goes to the Telégrafo's engineer this week. Peter's prices are for the gate.

### From entry 26. The gate out of phase 0: Sunday 20 February 1972

The seed.

- **[settled]** Christopher lost the seed that made the mills' paper of 7 to 19 February. The paper and the two sheets stand. That fortnight is never scored, and the gate was taken without a score. Ruled by Christopher on 29 December 2026. The departure is in section 12.
- **[settled]** The guard. On its first use `outside/mills` writes a mark of the seed to the repository, a short salted hash. After that `outside/mills` and `outside/score` refuse a seed whose mark differs, and say so. Ruled the same day.
- **[settled]** A new seed from Monday 21 February. Each mill's levels are fixed in `mills.toml` from what its paper of the fortnight shows, and each stock opens from its last figure on paper. Habits are drawn from the new seed. Ruled the same day.
- **[settled]** Christopher runs the mills once a week. The command takes the week, the rows that went back to the mills the week before, and Flores's acts of that week. Ruled the same day. It overtakes the turn of four weeks for the mills' paper.
- **[settled]** Flores's standing orders are a file inside the seal. The mills' truth obeys them within the week, after the days the reading took that week, from the line to the desk. Ruled the same day.
- **[settled]** A count differs from the book, by a small error and by a loss drawn from the seed. Ruled the same day.

The Havana report.

- **[settled]** Every line of the draft that was found or settled stands, and Christopher ruled the invented lines one by one on 29 December 2026. The report is `inside/report-from-havana.txt`, as the engineer's own. Each invented line is in section 12.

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
