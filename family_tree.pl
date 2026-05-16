% Facts: parent(Parent, Child)
parent(john, mary).
parent(john, james).
parent(jane, mary).
parent(jane, james).
parent(mary, ann).
parent(mary, mark).
parent(james, lucy).
parent(james, leo).
parent(susan, john).
parent(robert, john).

% Gender facts (for aunt/uncle/cousin relationships)
male(john).
male(james).
male(mark).
male(leo).
male(robert).
female(jane).
female(mary).
female(ann).
female(lucy).
female(susan).

% Rules
grandparent(GP, GC) :- parent(GP, P), parent(P, GC).

parent_of(P, C) :- parent(P, C).
child_of(C, P) :- parent(P, C).

sibling(X, Y) :- parent(P, X), parent(P, Y), X \= Y.

grandparent_of(GP, GC) :- grandparent(GP, GC).

cousin(X, Y) :- parent(PX, X), parent(PY, Y), sibling(PX, PY).

uncle(U, X) :- male(U), parent(P, X), sibling(U, P).

aunt(A, X) :- female(A), parent(P, X), sibling(A, P).

% Query examples (run after loading):
% ?- grandparent(john, GC).
% ?- uncle(james, ann).
% ?- cousin(ann, lucy).