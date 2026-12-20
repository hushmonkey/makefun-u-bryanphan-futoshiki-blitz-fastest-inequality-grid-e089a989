# Futoshiki Blitz Solver

Fastest inequality grid solver for the [make.fun](https://make.fun/c/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) Futoshiki Blitz bounty.

Solves batches of Futoshiki puzzles (N from 4 to 8): fill an N by N grid with numbers 1 to N so every row and column holds each number once, every given number is kept, and every inequality holds. Stdlib-only Python 3.13, entrypoint `main.py`.

## Badges

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/c/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/hushmonkey/makefun-u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/rank.svg)](https://make.fun/c/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/hushmonkey/makefun-u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/reward.svg)](https://make.fun/c/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

## How it works

`main.py` reads a batch from `/input/<id>.in` (or stdin locally) and writes solved grids to `/output/<id>.out` (or stdout). It uses bitmask domain masks, queue-driven constraint propagation (row/column uniqueness and inequality bounds), and MRV backtracking.

## License

[MIT](LICENSE)
