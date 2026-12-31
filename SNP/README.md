# SNP: simple numeric planning

14 domains, 306 instances. The class definitions and the naming rules are in the [top-level README](../README.md).

| domain | source | track | instances | note |
|---|---|---|---|---|
| [block-grouping](block-grouping/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [counters](counters/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [ext-plant-watering](ext-plant-watering/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [farmland](farmland/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [farmland-with-minimize](farmland-with-minimize/) | this repository (earlier layout) | unspecified | 20 | variant of farmland: every move also increases (cost), and every instance has the metric minimize (cost) |
| [fn-counters-inv-sat](fn-counters-inv-sat/) | [Patty](https://github.com/matteocarde/patty), `files/fn-counters-inv` | sat | 11 | track by instance scale, assigned by this collection (the source names no track) |
| [fn-counters-rnd-sat](fn-counters-rnd-sat/) | [Patty](https://github.com/matteocarde/patty), `files/fn-counters-rnd` | sat | 33 | track by instance scale, assigned by this collection (the source names no track) |
| [fn-counters-sat](fn-counters-sat/) | [Patty](https://github.com/matteocarde/patty), `files/fn-counters` | sat | 11 | track by instance scale, assigned by this collection (the source names no track); domain file equals counters up to formatting; 3 of the 11 instances equal counters instances |
| [line-exchange-snp](line-exchange-snp/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 | domain file is named domain_snp.pddl in the source |
| [pathwaysmetric](pathwaysmetric/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); also in the earlier layout of this repository | unspecified | 20 |  |
| [petri-net](petri-net/) | [IPC 2026 numeric dataset](https://github.com/ipc2026-numeric/ipc2026-dataset) | unspecified | 20 |  |
| [plant-watering-sat](plant-watering-sat/) | [Patty](https://github.com/matteocarde/patty), `files/plant-watering` | sat | 51 | track by instance scale, assigned by this collection (the source names no track) |
| [sailing](sailing/) | [IPC 2023 numeric dataset](https://github.com/ipc2023-numeric/ipc2023-dataset); the instances are also in the earlier layout of this repository | unspecified | 20 |  |
| [sailing-alt](sailing-alt/) | this repository (earlier layout) | unspecified | 20 | domain file differs from sailing: the sign of the x effect is swapped between go_south_west and go_south_east; same instances |
