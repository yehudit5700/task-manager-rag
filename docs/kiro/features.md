# Features

All features described here are verified by reading `src/app/app.component.ts` and `src/index.html`.

---

## Implemented and Functional Features

### 1. Task List Display

**Source:** Template lines 56–69 (`app.component.ts`)

Tasks are rendered with `*ngFor="let task of visibleTasks"`. Each row shows:
- A circular check button (toggles completion)
- Task title (struck through when completed via `.completed` CSS class)
- Task description (smaller text beneath the title)
- Project tag with a purple badge
- Priority badge — colour-coded: red for high (`גבוהה`), amber for medium (`בינונית`), default blue for low
- Status text
- Due date string
- A delete button (×)

**Four seed tasks** are hard-coded in the class (lines 103–106), covering all three statuses and two of the three priority levels.

---

### 2. Status Filter

**Source:** Template lines 54–59 and class line 117 (`visibleTasks` getter)

A `<select>` element bound via `[(ngModel)]` to `filterStatus`. Options:
- `הכל` — shows all tasks (no filter)
- `פתוחה` — open tasks
- `בתהליך` — in-progress tasks
- `הושלמה` — completed tasks

The `visibleTasks` getter returns `this.tasks` unchanged when `filterStatus === 'הכל'`, otherwise it calls `Array.filter`.

**Note:** The sidebar "Completed tasks" button (`משימות שהושלמו`, template line 29) sets `filterStatus = 'הושלמה'` on click, which activates the same filter. The sidebar button does not change its own visual `active` state — the `active` CSS class is static on the "Task Board" button (line 28). This is a UI inconsistency (see `warnings-and-limitations.md`).

---

### 3. Toggle Task Completion

**Source:** `toggleTask` method, line 121; check button, template line 62

Clicking the circular check button calls `toggleTask(task)`. The logic:
- If `task.status === 'הושלמה'` → sets it to `'פתוחה'`
- Otherwise → sets it to `'הושלמה'`

Tasks that were `'בתהליך'` are toggled to `'הושלמה'` on click, and then back to `'פתוחה'` on a second click. The intermediate `'בתהליך'` state cannot be restored via the toggle button.

The check button gains the CSS class `checked` when `task.status === 'הושלמה'` (template line 62), turning it green.

---

### 4. Delete Task

**Source:** `deleteTask` method, line 122; delete button, template line 65

Clicking the `×` button calls `deleteTask(task.id)`, which replaces `this.tasks` with a new array that excludes the task with the matching `id`. The deletion is immediate with no confirmation dialog.

---

### 5. Add New Task (Modal Form)

**Source:** `openNewTask`, `closeForm`, `addTask`, `emptyDraft` methods, lines 123–130; modal template, lines 82–98

**Opening:** The `+ משימה חדשה` button in the top-right header (template line 39) calls `openNewTask()`, which resets `draft` to empty values and sets `showForm = true`. The modal overlay appears.

**Form fields:**

| Field | Control type | Bound to | Default value |
|---|---|---|---|
| Title (כותרת) | `<input>` | `draft.title` | `''` (required) |
| Description (תיאור) | `<textarea>` | `draft.description` | `''` |
| Project (פרויקט) | `<select>` | `draft.project` | `'מערכת ניהול'` |
| Assignee (אחראי) | `<input>` | `draft.assignee` | `''` |
| Priority (עדיפות) | `<select>` | `draft.priority` | `'בינונית'` |
| Due date (תאריך יעד) | `<input type="date">` | `draft.dueDate` | `''` |

**Project `<select>` options are hard-coded** to `'מערכת ניהול'`, `'אתר החברה'`, `'תשתיות'` — identical to the three seed projects, but there is no programmatic link between the projects array and the form options.

**Submission:** `addTask()` checks `draft.title.trim()` is non-empty. If so, it prepends a new `Task` object to `this.tasks` with `status: 'פתוחה'` and `id: this.nextId++`, then closes the modal. New tasks appear at the top of the list.

**Closing:** Clicking the `×` button, the Cancel button, or the semi-transparent backdrop calls `closeForm()`.

---

### 6. Summary Statistics Cards

**Source:** Template lines 46–49; `countStatus` and `countPriority` methods, lines 118–120

Four stat cards, each showing a live count derived from `this.tasks`:
- **Total tasks** (`tasks.length`)
- **In progress** (`countStatus('בתהליך')`)
- **Completed** (`countStatus('הושלמה')`)
- **High priority** (`countPriority('גבוהה')`)

All four counters update immediately when tasks are added, deleted, or status-toggled, because Angular re-evaluates template expressions on every change-detection cycle.

---

### 7. Projects Section

**Source:** Template lines 71–79

Three project cards rendered with `*ngFor` over the `projects` array (lines 107–111). Each card shows:
- An emoji/symbol icon
- Project name
- Project description
- A static "Active" badge (`פעיל`)
- Progress percentage label
- A progress bar using `[style.width.%]="project.progress"`

The progress values (68, 42, 85) are **hard-coded** and do not reflect the actual ratio of completed tasks per project.

---

### 8. Welcome Banner and Date Display

**Source:** Template lines 42–44; `today` field, line 115

A banner displays a fixed Hebrew greeting ("Good morning 👋") and the current date. The date is formatted once at component construction time using `Intl.DateTimeFormat('he-IL', { dateStyle: 'full' })`. It does not update if the user leaves the tab open past midnight.

---

### 9. Empty State Message

**Source:** Template line 67

When `visibleTasks.length === 0`, a centred message reads: "אין משימות להצגה במסנן הנוכחי." ("No tasks to display for the current filter."). This is the only feedback for an empty list.

---

### 10. Responsive Layout

**Source:** `app.component.ts` styles block, last section (two `@media` rules)

- **≤ 1000 px:** Sidebar narrows to 190 px; stats grid becomes 2 columns; task rows stack vertically.
- **≤ 650 px:** Sidebar is hidden (`display:none`); main padding reduces; stat cards reduce padding; project grid becomes a single column.

---

## Features Visible in the UI but Non-Functional or Incomplete

### A. Sidebar "Completed Tasks" Navigation Item

**Source:** Template line 29

```html
<button class="nav-item" (click)="filterStatus = 'הושלמה'">✓ <span>משימות שהושלמו</span></button>
```

The button filters the task list correctly, but the `active` CSS class never moves to it. The "Dashboard" button (line 28) keeps `class="nav-item active"` permanently, so the sidebar never visually reflects which view is active.

### B. Static Project Progress

**Source:** Template lines 73–79; `projects` array lines 107–111

The progress bars display fixed numbers (68 %, 42 %, 85 %) and are never recalculated from actual task data. Adding or completing tasks has no effect on the progress bars.

### C. Fixed "Active" Project Status Badge

**Source:** Template line 74

Every project card displays a hard-coded "פעיל" ("Active") badge. There is no mechanism to mark a project as inactive or complete.

### D. Assignee Field Has No User List

**Source:** Modal template, line 90

The assignee field is a free-text `<input>`. There is no user registry, autocomplete, or validation of valid assignees. Any string is accepted.

### E. Project Field Disconnected from Projects Array

**Source:** Modal template, lines 88–89

The project `<select>` has three options hard-coded in the template HTML. Adding a project to the `projects` array would not add it to this dropdown.

### F. No Edit Functionality

There is no way to edit a task after it has been created. The only post-creation actions are toggle-completion and delete.

### G. No Sorting

Tasks are displayed in insertion order (seed tasks first, then newest-first for newly added tasks). There is no sorting control.

### H. No Due-Date Validation or Overdue Highlighting

Due dates are stored as plain strings (`dueDate: string`). No code compares them to the current date, so overdue tasks receive no special styling or warning.
