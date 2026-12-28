# computadoras

A retro-programming game. It is November 1971 in Santiago. A government that cannot buy large computers sets out to plan an economy with very small ones.

## What a retro-programming game is

Pick a moment in the past. Seal a set of machines at that moment. Build something that could have existed then.

Nothing inside the seal may know anything later than its date: no part, no document and no idea. The build is done with a modern AI coding agent, which is asked to work as an engineer of the period and is refused everything the period did not have.

Two principles govern it. The machine refuses wherever it can, and a rule refuses wherever the machine cannot. Every rule names the departure from the period that it answers.

## Why this moment

I chose it because it was an exciting time, politically and technologically, and this setup gives me a frame through which to explore both. It is done for fun, for curiosity and for self-education.

Three things happened within eleven days of each other.

- On 4 November 1971 the British cybernetician Stafford Beer landed in Santiago, invited to help Salvador Allende's government manage a newly nationalised economy.
- On 12 November he explained his model to the President.
- On 15 November, in California, Intel advertised the 4004, the first microprocessor anyone could buy.

History never joined those events. The historical project ran on one mainframe and a network of telex machines. This game asks what might have happened if somebody in the room had read the advertisement.

## The premise

Chile is running a socialist economy. It is short of hard currency and cannot buy large computers from the United States. It wants a networked system to manage supply, demand and distribution across the economy as a whole.

The answer tried here is a layered network of very cheap machines.

- **In each factory**, a node built round a 4004, with 1,024 bytes of program and 160 bytes of data, wired to a teleprinter the state already owns.
- **In each sector**, a home-built 12-bit minicomputer on the pattern of the PDP-8. Cuba built one in 1970, largely from Japanese parts, because it too was under embargo.
- **Between them**, telex lines at 50 baud.

No machine in the network ever holds the whole plan. The planning literature of the 1950s and 1960s had already described planning as an exchange of messages between a centre and enterprises, worked in rounds. Each node holds its own plant's figures and answers one small question at a time.

The game is finished when the network can balance planned supply against planned demand for one family of goods, overnight.

## The name

A computadora is the worker at the teleprinter. A computador is the machine. The repository is named for the workers.

## The rules

**The seal.** It rolls, because the build runs for sixteen months and the available parts change underneath it. Each phase has a release, and each release pins the emulators, a catalogue of parts that may be used, and the period documents in force. A part that is not in the catalogue is refused.

**The ledger.** Hard currency is scarce, so everything is priced before it is built: dollars against a ceiling of 500,000, program bytes against the PROMs that hold them, line time in seconds at 50 baud.

**The dice.** The work is done under fragile political and economic conditions. Courier consignments arrive short. Lines go down. Chips die. Budgets are cut. Each is a draw, made once and never re-rolled, and each is chosen to force a redesign and not merely a delay. If everything just works, nothing much has been asked of anybody.

**The cast.** A small invented team argues every technical decision: an architect who wants proof, an engineer who wants it running tonight, a Chilean systems analyst who knows what a plant can actually report, a planning economist, a Cuban attaché who would rather build than buy, and a student who speaks for the people the system is supposed to serve. They are a way of making decisions. They are not character fiction.

**Two voices.** The agent works as the engineer, who lives inside the seal and does not know he is emulated. Everything else, the emulators, the checks and the dice, is the room he works in. I speak as the commissioning minister.

**Departures.** Wherever the game departs from the period, it says so. The register is in FOUNDING.md.

## This is fiction

Salvador Allende, Fernando Flores, Stafford Beer and Oscar Varsavsky appear as characters. Every other named person is invented. Nothing here is a claim about what any real person said or did.

The songs and the poster under `inside/cultural-artefacts/` are invented for the game. Inti-Illimani and Víctor Jara did not write or perform them. The one real song about a computer from those years is Ángel Parra's "Litany for a Computer and a Baby About to Be Born", from 1972.

It is not a reconstruction of the historical Project Cybersyn, and it should not be read as one. For the history, read Eden Medina's *Cybernetic Revolutionaries* (MIT Press, 2011).

## What is here

| Path | What it is |
|---|---|
| `FOUNDING.md` | The frame for every decision: the cast, the seal, the ledger, the dice, the phases, the register of departures, and the findings of each experiment. Start here. |
| `CLAUDE.md` | The working rules for the coding agent. |
| `inside/` | Inside the seal. What runs on the machines, written as it would have been written then. |
| `outside/` | Outside the seal. The emulators, the wiring, the harness and the checks. The tests are from the future. The code is not. |

FOUNDING.md records what has actually run, and marks each finding as verified or not. Nothing is called proven until it has run.

## Running it

It has been run on Linux only. It needs git, make, a C++ compiler, Python 3 and the SDL2 development headers.

```sh
outside/emulators/build   # fetches MAME at a pinned release and builds it with the node's wiring beside it, fetches the second emulator at its pin, fetches Open SIMH at its pin and builds its PDP-8, and fetches FOCAL's tape and checks it against its hash
outside/spike0            # runs every check with no screen, exits non-zero on failure
outside/faults            # spoils the wiring ten ways in a copy, and shows that each bench check catches its fault
outside/thirty            # boots one node and then thirty together, and prints what they cost in time and memory
outside/order inside/order-1.txt 1   # checks an order against the parts catalogue for a week of the campaign
outside/draw <request> <number>      # makes one campaign draw from a pushed request, a later pushed commit that records the asking, and a number given afterwards
outside/trial <week> <listing> -- <keys>   # burns a listing, seats it in the node, strikes the keys, takes the mains off at the wall when told, and prints what her page shows
outside/pin <week> <listing> -- <pin> -- <keys>   # the same trial with the oscilloscope on one pin: its levels and how long each held
outside/second <week> <listing> -- <keys>  # makes the same trial on both emulators and says where they differ
outside/seat on | <keys> | page            # her seat: a sitting at the machine over many visits, showing only her page
outside/sit <brief> <card> <record folder>  # starts whoever plays Emilia as a separate session with her keyboard as its only tools, and lists everything she was given
outside/sit --papers <brief> <record folder> <paper> ...   # starts a sitter who has papers and no machine: no tool at all, one message that is the brief and then each paper whole, and the same list of what was given
outside/nets <paper> <paper> <sheet> ...   # compares two builders' papers net by net and prints each place where they join different points
outside/library/fetch                      # brings the scans of the maker's books named in the shelf record and checks each against its hash
```

The first build fetches the whole of MAME and took about five minutes on a sixteen-core machine. MAME is never edited, and the build stops if it has been.

## Standing on

- [MAME](https://github.com/mamedev/mame), for its 4004 core and its Busicom calculator.
- The recovered Busicom 141-PF program at [4004.com](https://www.4004.com), which is the program the 4004 was designed to run and is used here to check that the emulated chip behaves.
- The [bitsavers](https://bitsavers.org) archive, for the period manuals.
- [Open SIMH](https://github.com/open-simh/simh), for its PDP-8, which stands for the sector machine. It is under an MIT-style licence, with a clause that the authors' names are not used to promote anything. It is fetched at a pinned commit and never kept here.
- Douglas Jones's [PDP-8/E emulator](https://homepage.divms.uiowa.edu/~jones/pdp8/), of the University of Iowa. Its README says: "This is freeware, of uncertain function and uncertain utility. There are no restrictions on reuse or further distribution of this code for any purpose whatsoever." A copy is kept under `outside/emulators/jones/` with that README beside it. Nothing here runs it yet.
