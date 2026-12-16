# Warnings and Limitations

---

## Bugs and Potential Issues

### B-1. Toggle Destroys "In Progress" Status

**File:** `app.component.ts`, line 122

```typescript
toggleTask(task: Task): void {
  task.status = task.status === 'הושלמה' ? 'פתוחה' : 'הושלמה';
}
```

A task with status `'בתהליך'` ("In Progress") is treated as non-completed by this ternary, so clicking its check button sets it to `'הושלמה'`. Clicking again sets it to `'פתוחה'`. There is no way to restore the `'בתהליך'` status via the UI once the button has been clicked. This is a data-loss bug for in-progress tasks.

---

### B-2. `filterStatus` Is Typed as `string`, Not a Union Type

**File:** `app.component.ts`, line 112 (`filterStatus = 'הכל'`)

The field is inferred as `string`. If any code path assigns a value outside the four valid options (`'הכל'`, `'פתוחה'`, `'בתהליך'`, `'הושלמה'`), `visibleTasks` returns an empty array silently. TypeScript does not catch this because the type is `string`. Declaring it as `TaskStatus | 'הכל'` would make invalid assignments a compile error.

---

### B-3. No Feedback When Task Submission Fails Validation

**File:** `app.component.ts`, line 127; template line 85

`addTask()` returns early if `draft.title.trim()` is empty, with no message, toast, or field highlight. The user sees nothing happen. The `required` attribute on the title input provides a browser-level tooltip, but only if the browser's native form validation fires before `(ngSubmit)`. Whether it does depends on the browser; some skip native validation when a submit handler is present on the `<form>`.

---

### B-4. `today` Date Never Updates

**File:** `app.component.ts`, line 115

```typescript
today = new Intl.DateTimeFormat('he-IL', { dateStyle: 'full' }).format(new Date());
```

This is evaluated once when the component is instantiated. If a user leaves the application open past midnight, the date shown in the welcome banner remains yesterday's date.

---

### B-5. `nextId` Is Not Derived from Actual Task IDs

**File:** `app.component.ts`, line 112 (`nextId = 5`)

If the seed tasks ever change or if tasks are pre-populated from an external source with arbitrary IDs, `nextId = 5` could produce duplicate IDs. Currently safe only because the seed tasks use IDs 1–4 and the counter starts at 5.

---

### B-6. Sidebar Active State Is Static

**File:** `app.component.ts`, template line 28

```html
<button class="nav-item active">▦ <span>לוח משימות</span></button>
```

The `active` CSS class is hard-coded on the "Dashboard" nav item. Clicking "Completed Tasks" in the sidebar filters the list but the sidebar still visually indicates "Dashboard" is active. This is a UI state inconsistency.

---

### B-7. Description Is Trimmed but Title Is Not

**File:** `app.component.ts`, line 128

```typescript
this.tasks = [{ ...this.draft, id: this.nextId++, description: this.draft.description.trim(), status: 'פתוחה' }, ...this.tasks];
```

`description` is trimmed before saving; `title` is not. A title of `"  My Task  "` would be stored with the leading and trailing spaces. The validation guard (`draft.title.trim()`) does call `.trim()` for the emptiness check, but does not apply the trimmed value.

---

## Missing or Incomplete Functionality

### M-1. No Data Persistence

All task data is in memory. A page refresh or browser tab close resets the application to the four seed tasks. No `localStorage`, `sessionStorage`, IndexedDB, or backend API is used.

---

### M-2. No Task Editing

There is no edit button or inline editing on task rows. The only post-creation modifications are status toggle and deletion. Title, description, project, assignee, priority, and due date cannot be changed after a task is created.

---

### M-3. Project Progress Is Static

**File:** `app.component.ts`, lines 107–111

Progress values (68, 42, 85) are hard-coded. They do not update when tasks are added, completed, or deleted. The progress bars are decorative only.

---

### M-4. No Sorting or Search

Tasks are displayed in insertion order (seed tasks first; new tasks prepended). There is no way to sort by due date, priority, or status, and no search input.

---

### M-5. No Due Date Validation or Overdue Indication

`dueDate` is stored as a plain string. No code compares it to `new Date()`. Overdue tasks receive no visual distinction.

---

### M-6. Project `<select>` Disconnected from `projects` Array

**File:** `app.component.ts`, template lines 88–89

The three `<option>` elements are hard-coded HTML. The `projects` array (lines 107–111) is not used to generate them. Adding a fourth project to the array does not add it to the form.

---

### M-7. No User Management

The "assignee" field is a free-text input. There is no user registry, no authentication, and no user-based filtering. The user shown in the sidebar (`YA` / "משתמשת לדוגמה") is hard-coded template text with no backing data.

---

### M-8. No Tests

There are no `*.spec.ts` files and no test runner configuration. `npm test` will fail or require setup. No unit, integration, or end-to-end tests exist.

---

## Security Concerns

### S-1. No Input Sanitisation Beyond `title.trim()`

User-provided values (`title`, `description`, `assignee`) are bound directly to the DOM through Angular's template interpolation (`{{ }}`) and property binding. Angular's template engine escapes interpolated values by default, which prevents basic XSS via `{{ }}`. However, if any value were ever passed to `innerHTML`, `DomSanitizer` bypass, or a third-party library that renders raw HTML, injection would be possible. Currently there is no such path in the code.

---

### S-2. No Authentication or Authorisation

The application has no login screen, no session, and no access control. All task data is visible and modifiable by anyone who opens the page. This is acceptable for a local prototype but would need a complete auth layer for any production deployment.

---

### S-3. External Font Load from Google Fonts

**File:** `src/styles.css`, line 1

```css
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800&display=swap');
```

The application loads the Heebo font from Google's CDN at runtime. This means:
- The page fails to load the custom font if the user is offline or if Google Fonts is blocked.
- Google receives the user's IP address on font requests (privacy consideration).
- A CSP (Content Security Policy) must allow `fonts.googleapis.com` and `fonts.gstatic.com` to avoid blocking the font in a hardened deployment.

---

## Accessibility Concerns

### A-1. `aria-label` on Interactive Elements Is Partial

**File:** `app.component.ts`, template lines 62, 65

The check button has `aria-label="שינוי סטטוס"` ("Change Status") and the delete button has `aria-label="מחיקת משימה"` ("Delete Task"). However, neither `aria-label` includes the task title, so a screen reader user cannot tell which task they are acting on without additional navigation context.

---

### A-2. Modal Does Not Trap Focus

**File:** `app.component.ts`, template lines 82–98

The modal overlay uses a `<form>` with `*ngIf`. When it opens, focus is not programmatically moved into the modal, and focus is not trapped within it. A keyboard user can Tab out of the modal into the background page behind the overlay.

---

### A-3. No `aria-modal` on Modal

The modal element has no `role="dialog"`, `aria-modal="true"`, or `aria-labelledby`. Screen readers may not announce it as a modal dialog and may expose the background content while the overlay is open.

---

### A-4. Sidebar Hidden via `display: none` at 650 px

**File:** `app.component.ts`, styles block, last `@media` rule

```css
@media(max-width:650px){ .sidebar{display:none} ... }
```

The sidebar and its navigation are completely hidden on small screens with no alternative navigation provided. The "Completed Tasks" filter is only accessible on mobile via the `<select>` dropdown in the main content area.

---

### A-5. Status Filter `<select>` Has `aria-label` but No Visible Label

**File:** `app.component.ts`, template line 54

```html
<select [(ngModel)]="filterStatus" aria-label="סינון לפי סטטוס">
```

An `aria-label` is present, which is correct for screen readers. However, there is no visible `<label>` element associated with the select for sighted users who might not understand its purpose from context alone.

---

### A-6. Colour Used as the Only Priority Indicator

**File:** `app.component.ts`, styles block, `.priority.high` and `.priority.medium` rules

Priority badges are distinguished by colour only (red for high, amber for medium, blue for low). Users with colour vision deficiency cannot distinguish priorities by colour alone. The text label (e.g. "גבוהה") is present alongside the colour, which mitigates this, but the visual design relies primarily on colour.

---

### A-7. `×` Delete Button Has No Visible Focus Style

The delete button uses `border: 0; background: transparent` with no `:focus-visible` style defined. A keyboard user may not be able to see which delete button is focused.

---

## Technical Debt and Limitations

### T-1. Monolithic Component Prevents Unit Testing

All state, template, styles, and logic are in one class. There is no way to unit-test `addTask()` or `toggleTask()` without loading the entire Angular component, including its template, in a `TestBed`. Extracting a `TaskService` would make business logic independently testable.

---

### T-2. Unused Dependencies Increase Bundle Size

`@angular/router` and `@angular/animations` are listed as runtime dependencies but are not used. While tree-shaking removes unused code from the production bundle, keeping them in `dependencies` is misleading and may import unexpected side effects.

---

### T-3. Minified Inline Styles Are Hard to Maintain

The `styles` block in the `@Component` decorator is a single minified string with no line breaks between rules. Any change requires manually navigating a wall of concatenated CSS. IDE tooling (lint, autocomplete) is degraded for inlined styles compared to separate `.css` files.

---

### T-4. No Output Directory Configured in `angular.json`

The `angular.json` build options block does not specify an `"outputPath"` key. Angular CLI will use its default (`dist/task-manager-source`). This is functional but implicit.

---

### T-5. `"analytics": false` Suggests a Previously Different Default

**File:** `angular.json`, last line of `cli` section

The explicit `"analytics": false` indicates this configuration was generated by the Angular CLI (which prompts about analytics on new project creation). This is harmless but confirms the project was scaffolded with the CLI rather than created manually.
