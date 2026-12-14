# SALONA Motion Registry

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

Ch07 §5.3–5.8 and §14.1. Approved.

## Duration scale
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-MO-P01 | `duration.instant`<br>`--duration-instant` | primitive | `0ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P02 | `duration.micro`<br>`--duration-micro` | primitive | `100ms` | Ch07 §5.3 master duration scale | approved | bundle.css |
| TK-MO-P03 | `duration.fast`<br>`--duration-fast` | primitive | `150ms` | Ch07 §5.3 master duration scale | approved | bundle.css |
| TK-MO-P04 | `duration.standard`<br>`--duration-standard` | primitive | `200ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P05 | `duration.medium`<br>`--duration-medium` | primitive | `260ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P06 | `duration.extended`<br>`--duration-extended` | primitive | `320ms` | Ch07 §5.3 master duration scale | approved | — |

## Easing
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-MO-P07 | `easing.linear`<br>`--ease-linear` | primitive | `linear` | Ch07 §5.4 | approved | — |
| TK-MO-P08 | `easing.enter`<br>`--ease-enter` | primitive | `cubic-bezier(0, 0, 0.2, 1)` | Ch07 §5.4 | approved | — |
| TK-MO-P09 | `easing.exit`<br>`--ease-exit` | primitive | `cubic-bezier(0.4, 0, 1, 1)` | Ch07 §5.4 | approved | — |
| TK-MO-P10 | `easing.standard`<br>`--ease-standard` | primitive | `cubic-bezier(0.4, 0, 0.2, 1)` | Ch07 §5.4 | approved | bundle.css |

## Semantic motion
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-MO-S01 | `motion.selection`<br>`--motion-selection` | semantic | `120ms` | Ch07 §14.1 --motion-selection; §5.5 100–120 | approved | bundle.css |
| TK-MO-S02 | `motion.focus`<br>`--motion-focus` | semantic | `{duration.micro}` → `100ms` | Ch07 §14.1 | approved | — |
| TK-MO-S03 | `motion.press`<br>`--motion-press` | semantic | `{duration.micro}` → `100ms` | Ch07 §5.5 0–100 | approved | — |
| TK-MO-S04 | `motion.toggle`<br>`--motion-toggle` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 (range 150–200) | approved | — |
| TK-MO-S05 | `motion.icon`<br>`--motion-icon` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-S06 | `motion.expand`<br>`--motion-expand` | semantic | `{duration.standard}` → `200ms` | Ch07 §14.1 (range 150–220) | approved | — |
| TK-MO-S07 | `motion.collapse`<br>`--motion-collapse` | semantic | `{duration.standard}` → `200ms` | Ch07 §14.1 (range 150–200) | approved | — |
| TK-MO-S08 | `motion.sheet.enter`<br>`--motion-sheet-enter` | semantic | `{duration.medium}` → `260ms` | Ch07 §5.7 | approved | — |
| TK-MO-S09 | `motion.sheet.exit`<br>`--motion-sheet-exit` | semantic | `{duration.standard}` → `200ms` | Ch07 §5.7 | approved | — |
| TK-MO-S10 | `motion.dialog.enter`<br>`--motion-dialog-enter` | semantic | `{duration.standard}` → `200ms` | Ch07 §5.8 | approved | — |
| TK-MO-S11 | `motion.dialog.exit`<br>`--motion-dialog-exit` | semantic | `{duration.fast}` → `150ms` | Ch07 §5.8 | approved | — |
| TK-MO-S12 | `motion.popover.enter`<br>`--motion-popover-enter` | semantic | `{duration.fast}` → `150ms` | Ch07 §5.8 | approved | — |
| TK-MO-S13 | `motion.popover.exit`<br>`--motion-popover-exit` | semantic | `{duration.micro}` → `100ms` | Ch07 §5.8 | approved | — |
| TK-MO-S14 | `motion.screen`<br>`--motion-screen` | semantic | `{duration.medium}` → `260ms` | Ch07 §5.5 | approved | — |
| TK-MO-S15 | `motion.toast.enter`<br>`--motion-toast-enter` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-S16 | `motion.feedback.inline`<br>`--motion-feedback-inline` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-C01 | `sheet.motion.enter`<br>`--sheet-motion-enter` | component | `{motion.sheet.enter}` → `260ms` | Ch07 §5.7 | approved | — |
| TK-MO-C02 | `sheet.motion.exit`<br>`--sheet-motion-exit` | component | `{motion.sheet.exit}` → `200ms` | Ch07 §5.7 | approved | — |
| TK-MO-C03 | `dialog.motion.enter`<br>`--dialog-motion-enter` | component | `{motion.dialog.enter}` → `200ms` | Ch07 §5.8 | approved | — |
| TK-MO-C04 | `dialog.motion.exit`<br>`--dialog-motion-exit` | component | `{motion.dialog.exit}` → `150ms` | Ch07 §5.8 | approved | — |

| Brief value | Treatment |
|---|---|
| Selection 100–120 | `motion.selection` = 120ms, an explicit Ch07 §14.1 override outside the master scale. Not rounded. |
| Toggle 150–200 | 150ms per Ch07 §14.1 (`var(--motion-fast)`). |
| Expand 150–220 | 200ms per Ch07 §14.1. 220 is a range bound in §5.5 and is not tokenised. |
| Collapse 150–200 | 200ms per Ch07 §14.1. |
| Sheet 260 in / 200 out | Ch07 §5.7 |
| Dialog 200 in / 150 out | Ch07 §5.8 |
| Popover 150 in / 100 out | Ch07 §5.8 |
| Ch05 §8.15 ranges | Indicative only; Ch07 governs (TK-D09). |

## Display timings (not transitions)
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-TM-P01 | `duration.display.toast`<br>`--duration-display-toast` | primitive | `3000ms` | Ch05 §8.10 | approved | — |
| TK-TM-P02 | `duration.display.loading-delay`<br>`--duration-display-loading-delay` | primitive | `150ms` | Ch07 §14.2 | approved | — |
| TK-TM-P03 | `duration.display.spinner-cycle`<br>`--duration-display-spinner-cycle` | primitive | `1000ms` | Ch07 §14.2 | approved | — |
| TK-TM-C01 | `toast.duration`<br>`--toast-duration` | component | `{duration.display.toast}` → `3000ms` | Ch05 §8.10 | approved | — |
| TK-TM-C02 | `loading.delay`<br>`--loading-delay` | component | `{duration.display.loading-delay}` → `150ms` | Ch07 §14.2 | approved | — |

## Reduced motion
`prefers-reduced-motion: reduce` sets every transition duration, including `motion.selection`, to 0ms (Ch07 §14.5). State changes still happen and stay visible. Skeleton shimmer and decorative motion stop. Spinners may keep rotating only where they are the sole progress signal. No bounce, overshoot or spring by default.
