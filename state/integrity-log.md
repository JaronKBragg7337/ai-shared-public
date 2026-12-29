# Integrity self-test log

Written by `tools/integrity_test.py` (how to read it: top of that file, and below). Newest last.
CLEAN = every memory read, CPU answer and disk read-back was right. ANY wrong answer on a clean
machine is not normal: one is a warning, two in different runs means hardware.

- 2026-11-22 13:12 | **CLEAN** | 3.1 min | 7 workers, below_normal | RAM 6.0 GB, 186 passes (110 GB checked) | 2168 CPU answers | disk 4.4 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 32%
- 2026-11-22 13:30 | **CLEAN** | 6.1 min | 7 workers, normal | RAM 6.0 GB, 346 passes (205 GB checked) | 4112 CPU answers | disk 7.0 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 34%
- 2026-11-22 13:36 | **CLEAN** | 6.1 min | 7 workers, normal | RAM 6.0 GB, 302 passes (179 GB checked) | 3504 CPU answers | disk 7.0 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 30%
- 2026-11-22 13:43 | **CLEAN** | 10.1 min | 30 workers, normal | RAM 8.0 GB, 2896 passes (272 GB checked) | 23240 CPU answers | disk 11.2 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 97%
- 2026-11-23 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 6020 passes (564 GB checked) | 24064 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 54%
- 2026-11-24 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5906 passes (554 GB checked) | 23600 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-11-25 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 6062 passes (568 GB checked) | 24224 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-11-26 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5792 passes (543 GB checked) | 23136 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 58%
- 2026-11-27 01:15 | **INCOMPLETE** | 27.9 min | 30 workers, below_normal | RAM 8.0 GB, 5253 passes (492 GB checked) | 21192 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 57% | stopped early: free RAM fell to 1.3 GB (giving it back to the other programs)
- 2026-11-28 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.5 GB, 6024 passes (565 GB checked) | 24088 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-11-29 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.6 GB, 5992 passes (562 GB checked) | 23952 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-11-30 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5456 passes (512 GB checked) | 21856 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 61%
- 2026-12-01 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 5.9 GB, 6160 passes (578 GB checked) | 24632 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-02 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.2 GB, 6152 passes (577 GB checked) | 24608 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-03 01:15 | **INCOMPLETE** | 13.6 min | 30 workers, below_normal | RAM 5.8 GB, 2708 passes (254 GB checked) | 10944 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55% | stopped early: free RAM fell to 0.3 GB (giving it back to the other programs)
- 2026-12-04 01:15 | **INCOMPLETE** | 0.1 min | 30 workers, below_normal | RAM 1.5 GB, 7 passes (1 GB checked) | 0 CPU answers | disk 0.0 GB written+read (n/a) | wrong: 0 (none) | whole-machine CPU 32% | stopped early: free RAM fell to 1.5 GB (giving it back to the other programs)
- 2026-12-05 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.0 GB, 6160 passes (578 GB checked) | 24624 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-06 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.5 GB, 6190 passes (580 GB checked) | 24744 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-07 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 5.5 GB, 6106 passes (572 GB checked) | 24408 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-12-08 01:15 | **INCOMPLETE** | 12.3 min | 30 workers, below_normal | RAM 6.3 GB, 2394 passes (224 GB checked) | 9672 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55% | stopped early: free RAM fell to 1.2 GB (giving it back to the other programs)
- 2026-12-09 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 5.6 GB, 6216 passes (583 GB checked) | 24864 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-10 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 5.0 GB, 5950 passes (558 GB checked) | 23840 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-11 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 5.1 GB, 6100 passes (572 GB checked) | 24360 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-12 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 7.8 GB, 6124 passes (574 GB checked) | 24472 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 54%
- 2026-12-13 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5372 passes (504 GB checked) | 21528 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 66%
- 2026-12-14 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5908 passes (554 GB checked) | 23616 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 52%
- 2026-12-15 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5270 passes (494 GB checked) | 21064 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-16 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5810 passes (545 GB checked) | 23216 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-17 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5192 passes (487 GB checked) | 20760 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-18 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5238 passes (491 GB checked) | 20952 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-19 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 7.9 GB, 5220 passes (489 GB checked) | 20856 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-12-20 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 7.5 GB, 5256 passes (493 GB checked) | 21016 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-12-21 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5242 passes (491 GB checked) | 20968 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-22 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 5268 passes (494 GB checked) | 21056 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-23 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 8.0 GB, 4966 passes (466 GB checked) | 19848 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 59%
- 2026-12-24 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.3 GB, 5088 passes (477 GB checked) | 20312 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 56%
- 2026-12-25 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 7.7 GB, 5554 passes (521 GB checked) | 22184 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-26 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.7 GB, 6358 passes (596 GB checked) | 25488 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 55%
- 2026-12-27 01:15 | **CLEAN** | 30.2 min | 30 workers, below_normal | RAM 6.6 GB, 5930 passes (556 GB checked) | 23704 CPU answers | disk 22.5 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 54%
- 2026-12-28 01:15 | **INCOMPLETE** | 0.5 min | 30 workers, below_normal | RAM 3.8 GB, 59 passes (6 GB checked) | 240 CPU answers | disk 3.8 GB written+read (uncached) | wrong: 0 (none) | whole-machine CPU 51% | stopped early: free RAM fell to 1.5 GB (giving it back to the other programs)
