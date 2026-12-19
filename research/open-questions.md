# Open Questions — Mathcad Prime MCP Reader

## RESOLVED Questions (Based on REAL XML Evidence from ALL 8 samples)

1. **Internal `.mcdx` structure** — RESOLVED.  
   ZIP archive with `worksheet.xml` as the root entry point.

2. **XML Element Paths & Namespaces** — RESOLVED.  
   Custom Mathsoft namespaces (`ml:`, `ws:`, `u:`, `p:`).

3. **Mathematical Expression Encoding** — RESOLVED.  
   Structured AST (`<ml:apply>`, `<ml:real>`, `<ml:id>`, `<ml:matrix>`, `<ml:program>`).

4. **Solve Block Structure** — RESOLVED.  
   Explicitly categorized via `solve-block-category="guess-value|constraint|solver"`.

5. **Programming Region Structure** — RESOLVED.  
   Structured AST (`<ml:program>`, `<ml:for>`, `<ml:if>`, `<ml:localDefine>`).

6. **Vector Encoding** — RESOLVED.  
   Confirmed: Vectors use `<ml:matrix>` with `cols="1"` or `rows="1"`. No distinct `<ml:vector>` tag exists.

7. **Function Definition Encoding** — RESOLVED.  
   Confirmed: Uses `<ml:function>` with `<ml:boundVars>` for parameters, followed by the body AST.

8. **Expression Encoding** — RESOLVED.  
   Confirmed: Assigned expressions use `<ml:define>`. Bare expressions are direct `<ml:apply>` children of `<math>`.

9. **Empty Document Encoding** — RESOLVED.  
   Confirmed: Contains an empty `<regions />` tag.

## OPEN Questions (To be resolved in Design / Implementation)

1. **AST-to-Pseudocode Translation.**  
   How exactly should the `<ml:apply>` prefix notation be converted into readable infix pseudocode during the generation phase?  
   — *To be resolved in `design.md`.*

2. **Special Symbols and Units.**  
   How are units (`u:` namespace) and special symbols (Greek letters, subscripts) attached to `<ml:id>` or `<ml:real>` elements?  
   — *To be handled during implementation (Phase 3/5) with extensible parsing logic.*

3. **Complete Operator Tag Inventory.**  
   Build a full list of `<ml:*>` operator tags (beyond `plus`, `mult`, `pow`, `equal`, `lessThan`) and their precedence/arity.  
   — *To be resolved during implementation, with extensibility in mind.*

## BLOCKERS REMOVED

The reverse-engineering phase is now **100% factually grounded** on all eight real `.mcdx` samples. The hallucinated "text-based `w:t`" approach has been completely discarded. 

**Phase 1 (Reverse Engineering) is COMPLETE.**  
**Phase 2 (Technical Design → `design.md`) can now proceed.**