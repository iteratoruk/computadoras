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

- **[settled]** Claude Code works as Peter. Christopher speaks as Flores, and is the final arbiter always.
- **[settled]** When Thomas and Peter disagree, Peter usually wins, because it is typically over a grand abstract idea that cannot be built.
- **[settled]** Flores's constraint is known to everyone on the project, tacitly. Thomas is not interested in questions of money.
- **[proposed]** Flores's rule. Each tier gets the cheapest machine that does its job. A bigger machine must name the job the smaller one cannot do.
- **[proposed]** The delegate's rule. Marcela answers from this document. Whatever is marked settled, she may state. Anything proposed or open goes to Flores as a message, and waits for his reply.
- **[settled]** Armando's rule. Nothing ships that Chilean staff cannot rebuild in Santiago from period documentation.
- **[settled]** Emilia's rules. The node shows the plant its own figures, in Spanish, before anything goes up the line. The node still works with the line cut. Norms are changed locally, and the change is visible upward.
- **[settled]** Quintana and Beer appear at phase gates only.

## 3. The seal

A seal is a line that nothing inside the system may cross: no part, no document and no idea later than its date. This build runs for sixteen months and the available parts change underneath it, so the seal rolls.

- **[settled]** The seal is kept as milestone releases of this repository, one per phase gate. Each release pins three things: the emulator versions, a parts catalogue, and the library of period documents in force.
- **[settled]** The catalogue is enforced. A machine is assembled from catalogue entries. Asking for a part that is not in the current release fails at build time.
- **[proposed]** Release tags are `phase-0`, `phase-1` and `phase-2`.
- **[proposed]** The opening is the week of 12 to 15 November 1971.
- **[settled]** The exercise ends when phase 2 is accepted, nominally March 1973. What happens to the country afterwards is outside the build.

### Technical seal [proposed]

| Release | Factory node may use | Sector machine may use |
|---|---|---|
| Phases 0 and 1 | The 4004 processor. The 4002 memory chip and the 4003 shift register. The original 1702 erasable PROM. Ordinary TTL. | A 12-bit machine on the PDP-8 pattern, 4,096 words, a teleprinter and paper tape. FOCAL in its 1969 release. |
| Phase 2 | As above, plus the 4008 and 4009 interface pair and the 1702A. All three date from the last quarter of 1972. | As above. |

- The 4001 is in no catalogue. It is a mask-programmed ROM, and using it means placing an order with Intel.
- **[settled]** The 8008 is in no catalogue. In November 1971 it is only theory, and nothing that is only theory gets bought.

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
- **[settled]** The sector machine is SIMH's PDP-8, pinned and unmodified, standing in for Santiago's own copy.
- **[proposed]** Do not lean on an emulator quirk. Record it as a finding.

## 5. The stack

- **[settled]** Factory tier: a node built round the 4004. About 400 of them at full rollout, one for each teleprinter the state already owns.
- **[settled]** Sector tier: a home-built 12-bit machine on the PDP-8 pattern, as Havana built in 1970. About 25.
- **[settled]** The mainframes are off-stage. They remain in the fiction as ODEPLAN's and Arthur Andersen's territory. They are not emulated.
- **[settled]** A plant with no node yet has a teleprinter only. That is the interim state, not a design.
- **[settled]** There is one place where code is made. The sector machine hosts the assembler for the factory nodes.
- **[open]** Which PDP-8 model Santiago copies. One Cuban source describes Havana's machine as following the slow serial 8/S.
- **[open]** The toolchain in phase 0, before any sector machine exists. See section 11.
- **[open]** The message format, and how a node handles the five-bit telegraph code.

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

The truckers' strike of October 1972 is kept as a named scenario, not as narrative. Phase 1 is due in September, so October is the stress test of rung 1 and the argument for rung 2: half the lines down, plants reporting late, the sector machine working from what it has. It is written as scenarios in Emilia's seat. Any fiction about what it meant lives in its own marked section and is Christopher's to write.

## 7. The ledger

The ledger is what the project counts. Every scarce thing has a unit and a rule, and nothing is built before it is priced. **[settled]**

| Resource | Unit | Rule |
|---|---|---|
| Dollars | One ledger, ceiling $500,000 | Every purchase is priced before it is made. Peter keeps the ledger. |
| Processors | Courier consignments | Nothing is built from parts not yet in stock. |
| Program store | PROMs of 256 bytes, about $35 each | Every feature is priced in PROMs before it is written. Phase 1 node budget: four, so **1,024 bytes**. |
| Node data | RAM chips of 40 bytes | Phase 1 node budget: four, so **160 bytes**, about twenty sixteen-digit numbers. |
| Line time | Seconds at 50 baud | Each plant gets a daily slot. Three minutes is about 1,200 characters. |
| Sector memory | 4,096 words | Whatever FOCAL leaves free is the whole budget. |
| Beer and Quintana | Visits | Phase gates only. |

**[proposed]** Every session opens with dollars left, nodes built, and parts in stock.

Hard currency is the only column that matters. Staff, lines and buildings are paid in escudos.

### The estimate behind the ceiling

Order of magnitude only. Most lines rest on one or two period prices and an estimate.

| Line | Basis | Dollars |
|---|---|---|
| Factory nodes, 400 | About $500 a node | 100,000 to 400,000 |
| Sector machines, about 25 | About $2,000 in parts | 40,000 to 75,000 |
| Tools and spares | PROM programmer, test gear, 20% spares | 30,000 to 80,000 |
| Beer | Four ten-day visits a year at $500 a day | about 35,000 |
| British consultants | One contract on the historical scale | about 85,000 |
| Couriers and travel | A dozen return trips | about 15,000 |
| **Total** | | **300,000 to 750,000** |

For scale: net reserves fell from about $378 million at the 1970 election to about $40 million by the end of 1971.

## 8. The dice

The project is played under fragile political and economic conditions. Part of the point is to adapt, improvise and live within constraints. If everything just works, Claude has merely been imported to 1971 and not much has been asked of it.

**[settled]** Four draws, each tied to a design pressure.

| Draw | When | Odds | What it forces |
|---|---|---|---|
| The suitcase | Each courier trip | Whole four times in six. Short by half once. Held until the next gate once. | Building with fewer parts than planned. |
| The line | Each plant, each day | Down one day in ten. One in three in October 1972. | Nodes that hold their figures and catch up. |
| The part | Each node, each week | One chip dies in one node-week in fifty. | Spares, and a node that can be repaired in Santiago. |
| The purse | Each phase gate | Cut one gate in three, by a fifth. | Re-pricing the next phase. |

- Tests are seeded. History is not. A check uses a fixed seed so that it can be replayed. A campaign draw is made once, logged in the ledger beside the dollars, and never re-rolled.
- No peeking. Peter learns what is in the suitcase when it is opened, not before he plans.
- The draw is made in the room. These are events in the world, not in the machine, so the harness draws.
- There is no draw for people.

## 9. The first thing to build [proposed]

One factory node on the bench.

```gherkin
Scenario: She enters the day's figure
  Given a factory node built from the phase 0 catalogue
  And it has four PROMs and four RAM chips
  And a teleprinter is on its line at 50 baud
  When the computadora types the day's production figure and ends the line
  Then the node prints the figure back to her in Spanish
  And the figure is still in the node after the line is cut and restored
  And the whole program fits in 1,024 bytes
```

It is the smallest thing that puts Emilia in the operator's seat, exercises the ledger, and tests all three of her rules that a single node can test.

## 10. What is already known

Spike 0 has run. No other spike has. Outside spike 0 the groundwork is still reading, not proof.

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
- **[proposed]** The teleprinter port costs no chips at the processor. The line comes in on TEST. It goes out on bit 0 of the output port of the first 4002. A 1 means space on both. Reset leaves the line at mark.
- Verified. The far end of the line is MAME's own serial receiver, set to 50 baud, five bits and one and a half stop bits. Somebody else's part judges our timing.
- Not done. The parts catalogue is not enforced. No release exists yet and the technical seal is still proposed. The spike's node was not assembled from catalogue entries.

#### The test program

- Verified. `inside/node/eco.lst` was assembled by hand, with its bytes beside its mnemonics. It costs 57 bytes of one PROM, five RAM characters and one level of the stack.
- Verified. It takes a character in from the line bit by bit, keeps each bit in RAM, and prints the character back. All 32 five-bit characters come back right. It assumes no telegraph code.
- Verified. The serial timing is all software. No part outside the processor and one RAM chip is used.
- Verified. The echo still works with the bit delay 7.4 per cent long or 7.4 per cent short. The edge was not looked for.
- Verified. The node is deaf while it prints. Three characters typed with no pause came back as one right, one wrong, and then nothing. This bears on the message format and on the scenario in section 9.
- Verified. The check can fail. With one byte of the program changed, 31 of 32 characters came back wrong.
- Finding, for spike 5. A driver that takes in and sends out one raw character is 57 bytes, under 6 per cent of the node's store. Code conversion, decimal input and storage are not in that figure.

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
- Unfilled PROM cells and empty sockets read as 00 here, which the 4004 takes as no operation. What an erased 1702 reads was not checked.

## 11. Spikes still needed

A spike is a short experiment that proves one thing before anything is built on it. These are in order. Each ends in findings written into this document.

0. **The loop on a factory node.** Pin a third-party 4004 core. Wire a program store, RAM and one teleprinter port round it. Run headless. Have the harness type at the teleprinter and read what is printed. Run the Busicom ROM as conformance. Done on 20 December 2026. The findings are in section 10.
1. **The phase 0 toolchain.** The mainframe is off-stage and no sector machine exists yet, so something must turn mnemonics into PROM contents in November 1971. Candidates: assembly by hand on paper; Intel's own assembler held in four PROMs, if an image survives; a stand-in for Intel's FORTRAN IV cross-assembler, treated as off-stage. This is **[open]** and needs a ruling before the first build.
2. **The loop on a sector machine.** Pin SIMH. Boot its PDP-8 headless with FOCAL 1969. Measure the words left free. Check whether FOCAL has a random function. Check how a 110-baud teletype machine meets a 50-baud telex line.
3. **The line.** A harness that carries five-bit characters at 50 baud between emulators, and can cut a line.
4. **The second emulator.** An independent 4004 implementation that runs the same PROM contents.
5. **1,024 bytes.** Whether a teleprinter driver, decimal input, storage and a printed echo fit. This decides whether the node budget in section 7 survives.
6. **The synthetic economy.** There is no plant data. Something outside the seal has to play the plants. Its design is **[open]**.

### Lookups still owed

- The sector count of ODEPLAN's 1962 table, and a copy of the table itself.
- The chip count for a PDP-8-pattern processor in TTL.
- 1972 prices for the 4002 and for the original 1702.
- Whether integrated circuits needed a US export licence for Chile in 1972.
- A better source for 4004 shipments. One weak source says roughly 10,000 by the end of 1972, which would make 400 processors about 4 per cent of world output.
- Whether Eastern bloc credit could have bought Hungarian PDP-8 clones.
- What an erased 1702 reads, all zeros or all ones.
- What it takes to put a logic level onto a Chilean telex line and take one off: the parts, their price, and the line current in Chile.

## 12. Register of known departures

Every rule names the departure from the period that it answers. Compromises are fine so long as it is known what is being done and why.

| Departure | The period fact | Why |
|---|---|---|
| The hardware cannot be bought | The historical squeeze was on credit. Cash sales continued. | The premise needs a reason to improvise. |
| Flores is the commissioning minister from the start | He was technical director of CORFO from 1970 and became a minister on 2 November 1972. | Christopher speaks as the minister. |
| The cast | The historical team was other people. | This is not the historical project. |
| A Cuban attaché advises | No such link is known. Cuba did build a PDP-8-pattern computer in 1970. | It makes the build route available in Santiago. |
| Varsavsky visits | One study finds no contact between the historical project and his models. | The economist's seat needs an outside voice. |
| The mainframes are off-stage | The historical software ran on an IBM 360/50. | Two emulated architectures, not three. The only runnable OS/360 is also a year too late. |
| Stock SIMH stands for Santiago's copy | A home-built clone would differ in speed and detail. | No emulator of a clone exists. |
| The factory node is wired by us | No such machine existed. | It is the thing being imagined. The three guards answer this. |
| 400 processors reach Santiago | Supply in 1972 was small and the route is personal. | It is the core premise. The suitcase draw keeps it honest. |
| The economy is synthetic | Real plants reported real figures. | There is no data. |
| The dice | History was not rolled. | Constraint is the point. |
| The harness, git and the tests | None existed. | The tests are from the future. The code is not. |
| Prices | Many are estimates. | Period price lists have not all been found. |
| The line is two logic levels | A teleprinter line is a current loop. | No model of the line's electrics is pinned. The interface is a lookup owed. |
| The far teleprinter is a perfect receiver | A teleprinter is a mechanism with its own speed and its own margin. | The pinned emulator offers a serial receiver, not a mechanism. |

## 13. Open decisions

- What the project is called inside the fiction.
- The opening date, the release tags and the technical seal table (section 3).
- Flores's rule and the delegate's rule (section 2).
- The first thing to build (section 9).
- The phase 0 toolchain (section 11).
- Which PDP-8 model is copied.
- The pilot sector, and the family of goods for phase 2.
- How much Soviet work the team knows, and who carries it.
- The wiring of the node's teleprinter port (section 10).

## 14. What was checked

Checked by search on 20 December 2026. Where sources disagree, both are given.

| Claim | Finding |
|---|---|
| 4004 launch | Announced 15 November 1971 in Electronic News. Shipping date disputed: July 1971 or December 1971. |
| 4004 price | $60 in small quantities by September 1972. Some sources give $200 at introduction. |
| 4004 limits | 4 KB of program, 640 bytes of data, a 10.8 microsecond instruction cycle, no interrupts. |
| 4002 | 40 bytes. |
| 4008 and 4009 | Fourth quarter of 1972. They attach standard PROMs without TTL glue. |
| 1702 and 1702A | The technology was shown in February 1971. The 1702 is dated 1971 and the 1702A the fourth quarter of 1972. One builder recalls about $35 a PROM a year or two later. |
| 8008 | April 1972, $120. |
| Intel's own tools | A cross-assembler and simulator in FORTRAN IV, and an assembler held in four PROMs. Dated in 1973 documents; first availability not established. |
| Telex | 50 baud, five-bit code, about 6.67 characters a second. |
| Teleprinters in Chile | 400 or 500 unused machines, depending on the source. |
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
| The telex line | A current loop. One source gives 40 mA for a German network. Another gives 60 mA for older machines. The figure for Chile is not known. |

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
- The Crypto Museum telex page, the piTelex project notes and a classiccmp list thread, for telex line currents. These want a better source before anything rests on them.
