# FOUNDING put in order: a proposal

Outside the seal. Written by the room on 28 December 2026, on Christopher's word of that day, for the gate out of phase 0. Nothing in FOUNDING.md is changed by it. Nothing is changed until Christopher says.

## What is wrong now

FOUNDING.md is 2,100 lines and some 314,000 characters. Section 10, "What is already known", is two thirds of it, and it is a diary: one block a week, each with that week's rulings, findings and corrections in the order they came. A rule is therefore in three places. It is stated in its own section, it is ruled in the block of the week it was ruled in, and it is amended in a later block. Section 8 already carries a line that a later line of the same section overtakes. Whoever reads the file to learn what is in force must read all of it, and the file is read whole at the start of every session.

The diary has a second fault. It mixes two kinds of statement that age differently. A ruling is in force until it is struck. A finding is true of the day it was made: "verified" says that a thing ran on that day, at that commit, and nothing about today.

## The two documents

The room proposes two files in place of one.

**FOUNDING.md, the rules as they stand.** Sections 1 to 9 and 11 to 14 as they are, with every settled line stated once, in the present tense, in the section it belongs to. Each line keeps its mark and gains a pointer: the date it was ruled and the entry of the log that has the reasoning. A line that was amended shows its present words only. Section 10 shrinks to what is known and still true, by subject and not by week: the node, the teleprinter and the line, the sector machine, the mills, the calendar. It would come to about a quarter of its present length.

**LOG.md, the history.** Section 10 as it is, block by block and byte for byte, with each block given a number. Nothing in it is edited afterwards. A correction is a new entry that names the entry it corrects, as Peter's papers are corrected. Findings go here first, dated, and a finding is copied into FOUNDING.md only when it has become something a decision rests on.

## What decides where a line goes

A line belongs in FOUNDING.md if a session that had not read the log would do the wrong thing without it. Everything else belongs in the log. By that test the settled lines of section 8 stay, the account of which commit made the week 10 draw goes, and the register of departures stays whole, because Armando's rule is judged from it.

## How it would be done

In one commit that moves and does not rewrite: section 10 is cut out into LOG.md unchanged, so that the history of every line can still be followed. In a second commit FOUNDING.md's sections are put in order, one section at a time, each line checked against the log entry that settled it. A check is added to `outside/spike0` that every settled line of FOUNDING.md names a log entry that exists. CLAUDE.md's "Read FOUNDING.md before anything else" stands, and gains "and the last four entries of LOG.md".

## What is wrong with this

The second commit is a rewrite of the frame by the room, and the room is not the arbiter. A rule can change meaning when it is lifted out of the week that explains it. The room proposes that Christopher reads the second commit as a diff before it is pushed, section by section, and that any line he does not pass stays in its old words. Splitting the file also makes it possible to read the rules and skip the history, which is the point and also the risk: the history holds the reasons, and a rule without its reason is the kind that gets bent.

The work is about a session. It should not be done inside a turn.
