#!/usr/bin/env python3
"""
Pajama Day has a way of rearranging the whole household before breakfast.
It starts with a small announcement delivered at maximum volume.
Someone has remembered the theme day at exactly the wrong moment.
The backpack is already zipped, the shoes are already half on.
Then the calendar on the fridge suddenly becomes very important.
A seven-year-old treats a school theme like a signed contract.
There is no casual interpretation available once she has decided.
Fuzzy pants are not a suggestion, they are a public promise.
Slippers become formal footwear if she says they count.
A robe worn over regular clothes apparently counts double.
Parents, meanwhile, are still negotiating with the coffee maker.
We imagine we can drop her off and quietly return to normal.
She imagines we are part of the delegation.
That is where the trouble, and the comedy, begins.
Children commit with their whole chest and no exit strategy.
Adults commit with conditions, calendars, and plausible deniability.
Put those two energies in one car and something has to give.
Usually it is the adult's dignity, offered up before eight.
The school gate is full of parents pretending this was planned.
Some wear matching sets like they rehearsed in the mirror.
Others wear yesterday's shirt and hope nobody looks down.
Our daughter would notice immediately, of course.
She has the audit instincts of a tiny compliance officer.
If she is brave enough to wear stars in daylight, why not me.
That logic is impossible to argue with before coffee.
It is also, annoyingly, kind of fair.
She did not ask for a speech about professionalism.
She asked, without asking, whether I was in or out.
Being in means the flannel pants come out of the drawer.
Being in means the neighbours get a small morning show.
Being in means accepting that comfort can look ridiculous.
The funny part is how quickly pride changes sides.
At first pride says dress like a grown-up, always.
Five minutes later pride says do not be outdone by second grade.
That second voice is louder, and it is wearing bunny slippers.
A seven-year-old cannot drive, vote, or reach the top shelf.
But she can set the dress code for an entire family.
She can turn a Tuesday into a parade with one sentence.
She can make hesitation look like betrayal of the team.
So the excuse is not really about being tired or lazy.
It is about loyalty, measured in elastic waistbands.
It is about showing up in the uniform she chose.
It is about losing a contest nobody else entered.
Parents tell themselves we are modelling confidence.
Really we are modelling surrender, but make it cheerful.
There is a difference, and children can spot both.
They remember who played along when it mattered to them.
They forget the emails, the meetings, the sensible shoes.
They remember the morning Dad matched the pajamas.
Or Mum, or whoever drew the short straw at drop-off.
That memory is worth more than looking normal at the gate.
Also, honestly, pajamas are comfortable for a reason.
If society wanted us in trousers, it should not invent theme days.
Blame the school newsletter, blame the tiny enforcer.
Blame the part of me that refuses to finish second.
Second place to a seven-year-old in a blanket cape.
No thank you, I have standards, they are just very soft now.
So here is the line, delivered with a straight face.
No apology, no long explanation, no dressing it up.
The commitment is the joke, and the joke is the point.
"""

import os

TEXT = "It's Pajama Day at my daughter's school, and I'm not letting a seven-year-old out-commit me."


def main() -> None:
    # Revision note: the carpool line is where commitment gets tested,
    # because every other parent can see exactly who chickened out.
    # A tiny length guard keeps an accidental edit from drifting long.
    if len(TEXT) > 200:
        raise ValueError("entry text exceeds the one-line limit")
    # The whole entry is one sentence, so the code stays deliberately plain.
    # Writing it exactly once keeps the output easy to verify by eye.
    # A trailing newline is friendly to terminals and simple checkers alike.
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
