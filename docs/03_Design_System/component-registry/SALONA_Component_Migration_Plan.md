# SALONA Component Migration Plan

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

Nothing below runs without the product owner's approval. The customer app is not modified by this registry.

## Phase 0. Discover (blocked on CM-D02)
1. Get repository access and the stack (web, iOS, Android, cross-platform).
2. Inventory existing app components and map each to a registry ID: compatible, needs token alignment, needs accessibility fixes, duplicate to consolidate, missing.
3. Record actual consumers per screen. Replace the reference-screen evidence in the Consumer Map.

## Phase 1. Tokens first
Load REG-01/02/03 into the app as variables, keeping existing names as aliases (REG-03 already does this for the Design Center). No visual change expected.

## Phase 2. Primitives
Icon, divider, price display, rating summary, status indicator, buttons (BT-01–07). These have the widest reuse and the least behaviour.

## Phase 3. Inputs and selection
IN-01–12 and SL-01–10, with keyboard, autofill and validation tests.

## Phase 4. Content and transaction
CL-01–15, sticky booking action. Composite components must import the primitives, not re-draw them.

## Phase 5. Temporary interfaces and system states
OV-01–07, LD, empty, error, unknown outcome, outcome screen. Needs the Functional Blueprint for lifecycle states (CM-D01).

## Rules
- Replace one component at a time behind the existing API where possible. Keep working functionality.
- Each swap needs: before/after screenshots at 320, 390 and 768, RTL and LTR, 200% text, keyboard and screen-reader checks, and regression tests for every consumer screen.
- Do not delete an old component before its consumers are moved. Mark it deprecated, then superseded.
- The Design Center and the app should end up rendering the same shared code.

## Design Center corrections (reference only, can be done now with approval)
- Re-theme all component cards from v1.0 neutrals to Fresh Coral (CM-D05): point tokens.css at REG-01 and remove the hardcoded v1.0 hex values in BottomNav, Button, Checkbox, DateSelector, FilterChip, Radio, StatusIndicator, TextField, TimeSlots, Toggle.
- Fix the textarea min-height 72 → 96 (CM-D07) and the bottom sheet motion text (CM-D06).
- Add demos for IN-12, CL-04, CL-13, CL-15, OV-01, OV-07 (CM-D04).
