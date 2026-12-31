# Numeric planning benchmarks, sorted by task class

A collection of numeric planning domains in PDDL (numeric fluents, no durative actions), gathered from
public benchmark sets and sorted into three classes of numeric planning tasks. Every domain has the same layout:

```
<CLASS>/<domain>/domain.pddl
<CLASS>/<domain>/instances/<problem files, names as in the source>
tools/classify.py
```

| class | domains | instances | list |
|---|---|---|---|
| RT | 15 | 300 | [RT/README.md](RT/README.md) |
| SNP | 14 | 306 | [SNP/README.md](SNP/README.md) |
| LNP | 29 | 653 | [LNP/README.md](LNP/README.md) |

A folder counts as one domain; variants and tracks of the same domain are separate folders (see "Names").
No domain of the collection falls outside the linear classes, so there is no `other/` directory.

## The classes

A numeric fluent that no action effect changes is a constant. The other numeric fluents are the numeric variables.

**RT, restricted task.** Every numeric condition compares one numeric variable with a constant, and every numeric
effect adds a constant to a variable or subtracts one. This is the restricted numeric language of Hoffmann (2003,
Sec. 4.1); the name RT and the definition used here are those of Kuroiwa et al. (2022a, Sec. 2).

**SNP, simple numeric planning** (also "simple-condition task", SCT). Effects as in RT; a condition may be a linear
inequality over several numeric variables. Simple numeric conditions are defined by Scala et al. (2020, Def. 6);
tasks with simple conditions are the SCT of Kuroiwa et al. (2022a, Sec. 2.1).

**LNP, linear numeric planning** (also "linear task", LT). Conditions are linear inequalities and an effect may add a
linear expression over the numeric variables; an assignment `v := e` is the additive effect `v += e - v`
(Hoffmann 2003, Sec. 4.3; Kuroiwa et al. 2022b; Kuroiwa et al. 2023, Sec. 2).

RT is contained in SNP and SNP in LNP. Each domain is listed in the smallest class that fits.

## The classification rule

`tools/classify.py` applies the following rule to the lifted domain file and to the goals of the problem files.
A fluent is "changing" if its function symbol occurs on the left-hand side of some action effect.

- **LNP**: some numeric effect is not a constant increment: the amount it adds or subtracts reads a changing fluent,
  or the effect is an assignment (`assign`, also of a constant, since `v := c` is `v += c - v`), or it is a
  `scale-up` or `scale-down`. A domain that is in LNP only because of assignments of constants carries the note
  "LNP only by constant assignment".
- **SNP**: every numeric effect adds or subtracts a constant, and some precondition or goal reads more than one
  changing fluent.
- **RT**: every numeric effect adds or subtracts a constant, and every numeric condition compares one changing fluent
  with a constant.
- **other**: an effect or a condition multiplies two changing fluents or divides by one.

Limits of the rule:

- It is decided on the lifted domain: a function symbol counts as changing as soon as one action changes one of its
  instances. A ground task may therefore need a smaller class than the folder its domain sits in.
- The metric of a problem file does not decide the class.
- A linear effect together with single-variable conditions is simply LNP.

## Names

- A domain taken from the IPC datasets keeps the folder name of the dataset. Other domains keep the name of their
  source, written with hyphens.
- `-opt` and `-sat` mark instance sets meant for optimal and for satisficing planners. The column "track" in the class
  READMEs is `opt`, `sat` or `unspecified`.
- A variant of a domain (another domain file, another metric, or another instance set) is a folder of its own.
  `-alt` marks a copy that differs from the IPC copy of the same name; the note in the class README says how.
  `expedition-ipc2026` is the IPC 2026 copy of `expedition`.

## Sources

- IPC 2023 numeric dataset: https://github.com/ipc2023-numeric/ipc2023-dataset
- IPC 2026 numeric dataset: https://github.com/ipc2026-numeric/ipc2026-dataset
- ENHSP, folder `ijcai18_benchmarks`: https://github.com/hstairs/enhsp
- Patty, folder `files`: https://github.com/matteocarde/patty
- The earlier layout of this repository (see the git history).

The files are copies of the sources with line endings normalised to LF. The licences of the sources apply to them.

## Adding a domain

1. Put the files into a folder `<name>/` with `domain.pddl` and `instances/`.
2. Run `python tools/classify.py <name>`; it prints the class, the effect or condition that forces it, and a note.
3. Move the folder to `<CLASS>/<name>/` and add one line to `<CLASS>/README.md`.
4. Run `python tools/classify.py` without arguments: it checks that every folder sits in the directory of its class.

## References

- Jörg Hoffmann. The Metric-FF Planning System: Translating "Ignoring Delete Lists" to Numeric State Variables.
  Journal of Artificial Intelligence Research 20 (2003), 291-341.
- Enrico Scala, Patrik Haslum, Sylvie Thiébaux, Miquel Ramirez. Subgoaling Techniques for Satisficing and Optimal
  Numeric Planning. Journal of Artificial Intelligence Research 68 (2020), 691-752.
- (2022a) Ryo Kuroiwa, Alexander Shleyfman, Chiara Piacentini, Margarita P. Castro, J. Christopher Beck. The LM-Cut
  Heuristic Family for Optimal Numeric Planning with Simple Conditions. Journal of Artificial Intelligence Research 75
  (2022), 1477-1548.
- (2022b) Ryo Kuroiwa, Alexander Shleyfman, J. Christopher Beck. LM-Cut Heuristics for Optimal Linear Numeric Planning.
  ICAPS 2022, 203-212.
- Ryo Kuroiwa, Alexander Shleyfman, J. Christopher Beck. Extracting and Exploiting Bounds of Numeric Variables for
  Optimal Linear Numeric Planning. ECAI 2023, Frontiers in Artificial Intelligence and Applications 372, 1332-1339.
