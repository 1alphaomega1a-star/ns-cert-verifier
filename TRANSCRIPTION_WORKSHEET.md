# Appendix B Transcription Worksheet

Precision rule for every row: 128-bit Arb/FLINT interval arithmetic.  
Every comparison must be a rigorous enclosure, never a floating-point approximation.

| ID  | Group | Descriptive name                      | Lean interface / consumption          | Appendix B location | Algebraic form (verbatim from paper) | arb comparison (exact enclosure test) | Status |
|-----|-------|---------------------------------------|---------------------------------------|---------------------|--------------------------------------|---------------------------------------|--------|
| C01 | A     | Residual norm bound                   | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C02 | A     | Residual threshold                    | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C03 | A     | Decay at spatial infinity             | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C04 | A     | Gradient decay                        | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C05 | B     | Cell-form pointwise bound             | IsCellFormBound                        | p. ___              |                                      |                                       | TODO   |
| C06 | B     | Cell-form integral bound              | IsCellFormBound                        | p. ___              |                                      |                                       | TODO   |
| C07 | B     | Cell neighbour consistency            | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C08 | B     | Layer decomposition condition         | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C09 | B     | Local coercivity estimate             | CoerciveNumbers                       | p. ___              |                                      |                                       | TODO   |
| C10 | C     | Multiplier density bound              | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C11 | C     | Contraction ratio                     | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C12 | C     | Fixed-point ball condition            | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C13 | C     | Weak-topology closure                 | CellSystemCondition                   | p. ___              |                                      |                                       | TODO   |
| C14 | D     | Rotation symmetry about y3            | IsPerturbation (symmetry)             | p. ___              |                                      |                                       | TODO   |
| C15 | D     | Period and rotation about y1          | IsPerturbation (symmetry)             | p. ___              |                                      |                                       | TODO   |
