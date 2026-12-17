# Card file schema

One JSON file per statement card: `cards/NN-slug.json` (NN = two-digit card index).
`build_cards.py` renders it into `papers/cards/NN-slug-workbook.html`,
`papers/cards/NN-slug-flowchart.html` and `papers/cards/NN-slug.pdf`.

The generator inserts the verbatim Coq text of every referenced declaration from
`engine/*.v`, and the output of `Print Assumptions` for it. Do not copy Coq source
into prose fields.

## Text rules (all prose fields)

- Plain text plus inline math `$...$` and display math `$$...$$`. Math must be valid
  in both KaTeX and LaTeX (amsmath/amssymb only; no `\operatorname*`, no macros of your own).
- Coq identifiers in prose: backticks, e.g. `` `abc_conjecture` ``. Nothing else uses backticks.
- No HTML, no Markdown other than backticks. No `<` or `>` outside math; use `$<$`.
- Short sentences. No marketing words ("deep", "exact", "complete", "universal",
  "unconditional") unless the Coq statement literally justifies the word.
- Every mathematical claim must be either (a) the literal content of a cited Coq
  declaration, (b) a standard textbook fact stated as such, or (c) a step of a
  solution that you have checked line by line.

## Fields

```json
{
  "index": 1,
  "id": "AbcInequalityFields",
  "slug": "01-abc-inequality-fields",
  "title": "ABC inequality over number fields",
  "cluster": "ABC & Szpiro",
  "classical_statement": "The conjecture as in the literature, 2-5 sentences.",
  "coq_summary": "What the engine proves about it, 1-4 sentences, naming hypotheses.",
  "status": "proved | conditional | special-case | stated-only",
  "status_note": "One sentence. For conditional: name the hypothesis and where it is assumed. For special-case: name the case.",
  "gap": "One or two sentences: how the Coq definition differs from the classical statement (weaker form, toy model, extra hypothesis). Empty string only if the Coq statement is literally the classical one.",
  "modules": ["P109_ABC", "P109a_EffectiveABCCutoff"],
  "bands": ["Definitions", "Core lemmas", "Main results"],
  "nodes": [
    {
      "id": "N1",
      "band": 0,
      "label": "Short title (max 8 words)",
      "coq": "P109_ABC.abc_conjecture",
      "explain": "What this declaration says, in math, 1-3 sentences. Must match the Coq statement.",
      "deps": []
    }
  ],
  "parts": ["Part title", "Part title"],
  "exercises": [
    {
      "id": "1.1",
      "part": 0,
      "title": "Short title",
      "coq": ["P109_ABC.some_lemma"],
      "node": "N2",
      "statement": "A self-contained problem whose answer is the content of the cited Coq declaration(s).",
      "hint": "One or two sentences.",
      "solution": "Complete argument. It must follow the Coq proof's strategy or be a correct standard proof of the same statement."
    }
  ]
}
```

- `status` values (highest that applies; `status_note` names the deciding theorem with file:line):
  - `proved`: a theorem whose only hypotheses are numeric side conditions concludes the card's
    Coq predicate for arbitrary parameters.
  - `special-case`: such a hypothesis-free theorem concludes the predicate only for specific
    instantiated data (fixed $\alpha$, fixed degrees, predicates set to `True`, engine-defined
    heights). `gap` must name the instantiation.
  - `conditional`: a theorem concludes the predicate from a named hypothesis (witness family,
    `abc_conjecture`, another pinpoint, a frontier record).
  - `stated-only`: no theorem concludes the predicate. A theorem that only takes it as a
    hypothesis does not count.
- `expansion` (optional until the audit fills it): marker for scope of specialist expansion.

  ```json
  "expansion": {
    "scope": true,
    "areas": ["arithmetic geometry", "Coq formalization"],
    "items": ["One concrete task per entry, with file:line where it applies."]
  }
  ```

  `scope` is true when at least one concrete task exists of these kinds: (a) a classical object
  the Coq statement lacks (curves, number fields, Galois representations, L-functions beyond
  partial sums) whose formalization would close part of the gap; (b) a hypothesis, witness family
  or frontier record that a specialist could try to discharge; (c) a classical statement,
  attribution or constant not checked against a literature source; (d) a predicate that no
  theorem concludes. `scope` false needs `areas` and `items` empty. Items follow the text rules.
  Rendered as a chip ("Specialist expansion: open" / "none identified") on the map, workbook,
  flowchart and PDF.
- `coq` names are `Module.declaration` where Module is the file name without `.v`.
  If the declaration is inside a Coq `Module`/`Section`, write the fully qualified path
  that `Print Assumptions SBP.<that>` accepts, e.g. `P115a_ArithmeticPinpoints.Inner.foo`.
- 8 to 16 nodes. `deps` point to node ids of declarations the Coq proof actually uses
  (visible in the proof script or the statement).
- 8 to 16 exercises, in 2 to 5 parts. Every exercise cites at least one Coq declaration,
  and every cited declaration must appear as a node.
