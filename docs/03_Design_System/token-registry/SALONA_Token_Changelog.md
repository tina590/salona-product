# SALONA Token Changelog

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0 | 2026-12-14 | First registry. 298 tokens consolidated from Ch02, Ch04, Ch05, Ch06, Ch07, Ch08 and the Design Center tokens.json. Added layers (proposed), scrim opacity (open), safe-area, test-width, image-ratio, per-size button and overlay tokens. Ch04 button 36/44 deprecated. Existing Design Center names kept as aliases. | Pending owner |

## Earlier token states in the Design Center
| Design Center version | Token change |
|---|---|
| 1.0.0 | tokens.json created from Ch02–Ch08 extracts; spacing marked proposed |
| 1.2.0 | Colour registry REG-01 linked |
| 1.3.0 | Typography registry REG-02 linked |
| 1.4.0 | This registry (REG-03) added as section 23 with the Token Studio card |

## How to change a token
Edit generator/tok_data.py only, run tok_build.py (must report 0 errors), run tok_write.py, add a row here with the decision ID and approval, bump the version (patch, minor or major as in the Master Registry §7).
