# A skeleton map of the GRH proof in Lean 4

`index.html` is one self-contained page. It shows the readable edition of
[grh-lean](https://github.com/lsernau/grh-lean) as a skeleton: each bone is one part of the
argument, and each bone rests on the bones below it. The other tabs list every file with its
imports, the glossary of `GUIDE.md` and the results table of `INDEX.md`.

To host it, enable GitHub Pages for this folder. To rebuild it:

    git clone https://github.com/lsernau/grh-lean
    python3 build.py grh-lean

`build.py` reads `grh/CONTENTS.md`, `grh/GUIDE.md`, `grh/INDEX.md` and the import lines of the
Lean files, and fills `template.html`. File titles, glossary and results are text of that
repository (Apache 2.0, Copyright 2026 Anthropic, PBC).

## License

The files written for this repository are under `LICENSE.md`: the PolyForm Noncommercial License 1.0.0 with its patent license and patent defense sections removed. No patent license is granted. Text taken from other repositories keeps the license of its source, as stated above.
