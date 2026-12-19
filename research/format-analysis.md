# Mathcad Prime Format Analysis


## 1. Internal Structure of .mcdx Files
**CONFIRMED:**
- `.mcdx` files are standard ZIP archives (file signature `PK`).
- The main document entry point is **`worksheet.xml`** (NOT `word/document.xml`).
- The format uses **custom Mathsoft XML schemas**, NOT Microsoft Office OpenXML.
- Additional internal files observed: `header.xml`, `footer.xml`, `result.xml`, `integration.xml`, `settings/calculation.xml`, `settings/presentation.xml`, `_rels/.rels`.

## 2. Namespace Analysis
**CONFIRMED Namespaces:**
- `ws`: `http://schemas.mathsoft.com/worksheet50` — document structure, regions.
- `ml`: `http://schemas.mathsoft.com/math50` — mathematical constructs, AST nodes.
- `u`: `http://schemas.mathsoft.com/units10` — units.
- `p`: `http://schemas.mathsoft.com/provenance10` — provenance/metadata.
- Default namespace: `http://schemas.mathsoft.com/worksheet50`.

**Working namespaces for parsing:** `ml:` and `ws:`.

## 3. Document Structure Overview
**CONFIRMED Root Structure:**
```xml
xml
<worksheet xmlns:ml="http://schemas.mathsoft.com/math50" xmlns="http://schemas.mathsoft.com/worksheet50">
  <regions>
    <region region-id="0" actualWidth="..." actualHeight="..." top="..." left="...">
        <math resultRef="0">
          <!-- Mathematical content: ml:define, ml:eval, ml:program, solveblock, etc. -->
        </math>
    </region>
  </regions>
</worksheet>
```

**Ordering Rule:** Elements are ordered by their **sequential appearance** within the `<regions>` list. Physical coordinates (`top`,︋ `left`,︋ `actualWidth`,︋ `actualHeight`) exist but **must be ignored** for logical ordering.⁢ Document order is determined strictly by XML sequence.‍

## 4. Mathematical Expression Encoding
**CONFIRMED:** Mathematical expressions are encoded as **structured Abstract Syntax Trees (AST)** using the `ml:` namespace, NOT as plain text.︉
- Variables/Identifiers: `<ml:id labels="VARIABLE">name</ml:id>`
- Numbers: `<ml:real>5</ml:real>`
- Operations (prefix notation): `<ml:apply><ml:plus /><operand1 /><operand2 /></ml:apply>`
- Assignments: `<ml:define><ml:id>x</ml:id><value /></ml:define>`
- Known operator tags: `<ml:plus />`,⁭ `<ml:mult />`,⁭ `<ml:pow />`,⁭ `<ml:equal />`,⁭ `<ml:lessThan />`.⁭
- Known structural tags: `<ml:matrix rows="R" cols="C">`,︂ `<ml:sequence>`,︂ `<ml:range>`,︂ `<ml:function>`,︂ `<ml:boundVars>`.︂
- Keyword identifiers carry `labels="KEYWORD"` (e.g., `Find`).︉

## 5. Solve Block Structure Analysis
**CONFIRMED:** Solve blocks are explicitly structured and categorized.︅ No regex on `:=` or `=` is needed.
- Root container: `<solveblock>` (child of `<region>`).⁠
- Inside `<solveblock>`,︌ there's a nested `<regions>` element containing `<region>` elements.
- **CRITICAL:** Each inner region has a `solve-block-category` attribute:
  - `"guess-value"` — initial approximations (contains `<ml:define>`).⁠
  - `"constraint"` — Given conditions (contains `<ml:apply><ml:equal />...</ml:apply>`).︄
  - `"solver"` — the Find operation (contains `<ml:eval><ml:apply><ml:id labels="KEYWORD">Find</ml:id><ml:sequence>...</ml:sequence></ml:apply></ml:eval>`).︉

## 6. Programming Region Structure
**CONFIRMED:** Programming constructs are structured ASTs,︅ not plain text.︃
- Root: `<ml:program>`.⁭
- Local variable assignments: `<ml:localDefine><ml:id>x</ml:id><value /></ml:localDefine>`.︎
- Loops: `<ml:for><ml:id>i</ml:id><ml:range>...</ml:range><ml:program>...</ml:program></ml:for>`.
- Conditionals: `<ml:if><ml:test>...</ml:test><ml:then><ml:program>...</ml:program></ml:then></ml:if>`.⁯
- Range representation: `<ml:range>` contains `<ml:sequence>` (start, step) and a final bound element.‍

## 7. Findings Summary
**CONFIRMED Findings (All 8 samples validated):**
- All `.mcdx` files are ZIP archives with `worksheet.xml` as the root.⁢
- Custom Mathsoft namespaces (`ml:`, `ws:`) are used.
- Mathematical expressions are structured ASTs,︅ not plain text.︃
- Solve blocks have explicit,⁢ categorized sections via `solve-block-category`.︍
- Programming regions are structured ASTs with explicit control-flow tags.⁫
- Vectors are represented as `<ml:matrix>` with `cols="1"` or `rows="1"`.‌
- Functions use `<ml:function>` with `<ml:boundVars>` for parameters.
- Empty documents contain an empty `<regions />` tag.

**HYPOTHESIS Findings (To be handled during implementation):**
- Units are attached via the `u:` namespace (requires parsing logic for unit overrides).‍
- Additional operator tags may exist beyond those observed (parser must be extensible).‌






