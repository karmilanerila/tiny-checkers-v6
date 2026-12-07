# tiny-checkers-v6

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun engine](https://img.shields.io/badge/make.fun-engine-green)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun checkers](https://img.shields.io/badge/make.fun-checkers-orange)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A compact deterministic checkers engine in under 4,096 bytes of Python,
written for the [tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk).

Bitboard move generation, negamax with alpha-beta and iterative deepening
on a fixed 12,000-node budget, transposition table, capture quiescence,
and an evaluation that values a king at 130 (not 300) with endgame
conversion pressure. Standard library only, no model calls, no clock in
the search: the same position always plays the same move.

[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=h379tqrk)
