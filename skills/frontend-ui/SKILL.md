---
name: frontend-ui
description: Review or implement responsive accessible frontend UI from an existing design. Use for keyboard navigation, responsive filters and visual states; skip backend-only changes.
---

# Frontend Ui

1. Read design tokens, shared components and the supplied design. Record target states and widths.
2. Use semantic controls with visible labels and focus indicators. Preserve logical tab order and return focus after dialogs.
3. Check narrow and wide layouts, long text and 200% zoom. Avoid horizontal overflow except where content requires it.
4. Announce async errors and status changes appropriately; make retry available by keyboard.
5. Capture before and after at both widths when a browser is available. Run accessibility checks and record manual gaps.

## Inputs and outputs

Provide a design or screenshot, target component and supported widths.

The result includes UI changes, keyboard findings and screenshots at the checked widths.

## Activation examples

Use for “Review the filter panel at mobile width and 200% zoom.”

Skip for “Rotate an API credential.”

## References

Source topics: ui-design, tailwind, shadcn, web-design-guidelines.
