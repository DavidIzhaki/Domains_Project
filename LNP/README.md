# LNP: linear numeric planning

29 domains, 653 instances. The class definitions and the naming rules are in the [top-level README](../README.md).

| domain | source | track | instances | note |
|---|---|---|---|---|
| [2048](2048/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 |  |
| [coins](coins/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 |  |
| [drone](drone/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 | LNP only by constant assignment |
| [elevator-num-sat](elevator-num-sat/) | [Patty](https://github.com/matteocarde/patty), `files/elevator-num` | sat | 2 | track by instance scale, assigned by this collection (the source names no track) |
| [factory-robot](factory-robot/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 | LNP only by constant assignment |
| [farmland-ln-sat](farmland-ln-sat/) | [Patty](https://github.com/matteocarde/patty), `files/farmland_ln` | sat | 50 | track by instance scale, assigned by this collection (the source names no track); 20 of the 50 instances equal the fo-farmland instances; domain file differs from fo-farmland |
| [fo-counters](fo-counters/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset) | unspecified | 20 |  |
| [fo-counters-alt](fo-counters-alt/) | this repository (earlier layout) | unspecified | 20 | same domain file as fo-counters; instances of the earlier layout: `(= (total-cost) 0)` added to the initial state, a few initial values differ |
| [fo-counters-inv](fo-counters-inv/) | [ENHSP](https://github.com/hstairs/enhsp), `ijcai18_benchmarks/fo_counters_inv` | unspecified | 20 |  |
| [fo-counters-rnd](fo-counters-rnd/) | [ENHSP](https://github.com/hstairs/enhsp), `ijcai18_benchmarks/fo_counters_rnd` | unspecified | 60 |  |
| [fo-farmland](fo-farmland/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [fo-sailing](fo-sailing/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); the instances are also in the earlier layout of this repository | unspecified | 20 |  |
| [fo-sailing-alt](fo-sailing-alt/) | this repository (earlier layout) | unspecified | 20 | domain file differs from fo-sailing: the sign of the x effect is swapped between go_south_west and go_south_east; same instances |
| [gear-car](gear-car/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 |  |
| [line-exchange-quantity-sat](line-exchange-quantity-sat/) | [Patty](https://github.com/matteocarde/patty), `files/line-exchange-quantity` | sat | 40 | track by instance scale, assigned by this collection (the source names no track) |
| [rainbowttles-opt](rainbowttles-opt/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | opt | 20 |  |
| [rainbowttles-sat](rainbowttles-sat/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | sat | 20 |  |
| [sailing-ln](sailing-ln/) | [Patty](https://github.com/matteocarde/patty), `files/sailing_ln` | unspecified | 20 | same 20 instances as fo-sailing under other file names; domain file differs from fo-sailing |
| [sailing-wind-opt](sailing-wind-opt/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | opt | 20 |  |
| [sailing-wind-sat](sailing-wind-sat/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | sat | 20 |  |
| [settlersnumeric](settlersnumeric/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset) | unspecified | 20 | LNP only by constant assignment |
| [settlersnumeric-alt](settlersnumeric-alt/) | this repository (earlier layout) | unspecified | 21 | LNP only by constant assignment; edited variant of settlersnumeric (changes listed at the top of domain.pddl); instances also initialise the vehicle fluents; one more instance (pfile0); extra file old_domain.pddl (the IPC domain in another formatting) |
| [tpp](tpp/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); the instances are also in the earlier layout of this repository | unspecified | 20 |  |
| [tpp-alt](tpp-alt/) | this repository (earlier layout) | unspecified | 20 | domain file differs from tpp only in the position of (total-cost) inside :functions; same instances |
| [zenotravel](zenotravel/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset) | unspecified | 20 | LNP only by constant assignment |
| [zenotravel-alt](zenotravel-alt/) | this repository (earlier layout) | unspecified | 20 | LNP only by constant assignment; variant of zenotravel: flight time from distance and speed (total-time); metric over total-time and total-fuel-used; own instances |
| [zenotravel-fuel](zenotravel-fuel/) | this repository (earlier layout) | unspecified | 20 | LNP only by constant assignment; variant of zenotravel: metric minimize (total-fuel-used); domain file equals zenotravel up to formatting; own instances |
| [zenotravel-time](zenotravel-time/) | this repository (earlier layout) | unspecified | 20 | LNP only by constant assignment; variant of zenotravel: flight time from distance and speed; metric minimize (total-time-used); own instances |
| [ztalloc-sum](ztalloc-sum/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 |  |
