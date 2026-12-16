# Business Logic

All logic is contained in `src/app/app.component.ts`. Line numbers reference that file.

---

## Methods

### `get visibleTasks(): Task[]` — lines 117–119

```typescript
get visibleTasks(): Task[] {
  return this.filterStatus === 'הכל' ? this.tasks : this.tasks.filter(t => t.status === this.filterStatus);
}
```

**Purpose:** Returns the subset of tasks to render.

**Rule:** If `filterStatus` equals `'הכל'` ("All"), return the full `tasks` array unchanged. Otherwise return only tasks whose `status` matches `filterStatus` exactly.

**Called by:** The template `*ngFor="let task of visibleTasks"` (template line 61).

**Note:** `filterStatus` is typed as `string`, not `TaskStatus`. Passing an arbitrary string would yield an empty list rather than a type error.

---

### `countStatus(status: TaskStatus): number` — line 120

```typescript
countStatus(status: TaskStatus): number {
  return this.tasks.filter(t => t.status === status).length;
}
```

**Purpose:** Counts tasks by status across the full (unfiltered) `tasks` array.

**Called by:** The stat cards for "In Progress" and "Completed" (template lines 47–48).

**Note:** This always counts all tasks, not just the currently visible ones. The stat cards remain accurate even when a filter is active.

---

### `countPriority(priority: Priority): number` — line 121

```typescript
countPriority(priority: Priority): number {
  return this.tasks.filter(t => t.priority === priority).length;
}
```

**Purpose:** Counts tasks by priority across the full `tasks` array.

**Called by:** The "High Priority" stat card (template line 49).

---

### `toggleTask(task: Task): void` — line 122

```typescript
toggleTask(task: Task): void {
  task.status = task.status === 'הושלמה' ? 'פתוחה' : 'הושלמה';
}
```

**Purpose:** Toggles a task between "Completed" and "Open".

**Business rule (verified):** Only two states participate in the toggle — `'הושלמה'` and `'פתוחה'`. A task in state `'בתהליך'` ("In Progress") is treated the same as `'פתוחה'` by this ternary, and after clicking it becomes `'הושלמה'`. Clicking again sets it to `'פתוחה'`, not back to `'בתהליך'`.

**Mutation:** This method mutates the task object in place (direct property assignment). Angular's change detection picks up the change because zone.js wraps the DOM event that triggered the call.

---

### `deleteTask(id: number): void` — line 123

```typescript
deleteTask(id: number): void {
  this.tasks = this.tasks.filter(t => t.id !== id);
}
```

**Purpose:** Removes a task permanently from the in-memory list.

**Business rule:** Deletion is by `id`. Because `nextId` is an incrementing counter starting at 5 (line 112), IDs are never reused within a session. No confirmation is requested.

**State change:** Replaces `this.tasks` with a new array (immutable update pattern), which guarantees Angular change detection picks up the change.

---

### `openNewTask(): void` — line 124

```typescript
openNewTask(): void {
  this.draft = this.emptyDraft();
  this.showForm = true;
}
```

**Purpose:** Resets the form draft to defaults and shows the modal.

**Business rule:** Opening the modal always resets the draft. If the user partially filled a previous form and dismissed it without saving, that data is discarded on the next open.

---

### `closeForm(): void` — line 125

```typescript
closeForm(): void {
  this.showForm = false;
}
```

**Purpose:** Hides the modal. Does not reset `draft` — that happens only on `openNewTask()`.

---

### `addTask(): void` — lines 126–129

```typescript
addTask(): void {
  if (!this.draft.title.trim()) return;
  this.tasks = [{ ...this.draft, id: this.nextId++, description: this.draft.description.trim(), status: 'פתוחה' }, ...this.tasks];
  this.showForm = false;
}
```

**Purpose:** Validates the form and creates a new task.

**Validation rule:** The only enforced rule is `draft.title.trim()` must be non-empty. If the title is blank or whitespace only, the method returns early without adding a task or closing the modal.

**Data rules applied on save:**
- `id` is assigned from `nextId++`
- `description` is `.trim()`'d (leading/trailing whitespace removed)
- `status` is always set to `'פתוחה'` ("Open") regardless of anything in the draft (the draft type does not include `status`)
- All other fields are spread from `draft` as-is (title is not trimmed — only description is)

**State change:** Prepends the new task to `tasks` using array spread. New tasks therefore appear at the top of the list.

---

### `private emptyDraft(): Omit<Task, 'id' | 'status'>` — lines 130–132

```typescript
private emptyDraft(): Omit<Task, 'id' | 'status'> {
  return { title: '', description: '', project: 'מערכת ניהול', assignee: '', priority: 'בינונית', dueDate: '' };
}
```

**Purpose:** Returns a fresh default form state.

**Defaults:** Project defaults to `'מערכת ניהול'`; priority defaults to `'בינונית'` ("Medium"); all text fields default to empty string.

---

## Business Rules Summary

| Rule | Where enforced | Notes |
|---|---|---|
| Task must have a non-empty, non-whitespace title to be saved | `addTask()` line 127 | Only validation in the application |
| New tasks start with status "Open" | `addTask()` line 128 | Hard-coded, not user-selectable |
| Toggling a completed task returns it to "Open", not "In Progress" | `toggleTask()` line 122 | "In Progress" state is permanently lost after toggle |
| Deletion is immediate and permanent (within session) | `deleteTask()` line 123 | No undo, no confirmation |
| IDs are session-unique incrementing integers starting at 5 | `nextId` field line 112 | Seed tasks use IDs 1–4 |
| Opening the new-task form always resets previous draft data | `openNewTask()` line 124 | No draft persistence |
| All task counts in stat cards reflect the full task list, not the filtered view | `countStatus`, `countPriority` lines 120–121 | Intentional design |

---

## State Changes and User Interactions

| User action | State change | UI effect |
|---|---|---|
| Click "New Task" button | `showForm = true`, `draft` reset | Modal appears |
| Click modal backdrop or Cancel | `showForm = false` | Modal disappears |
| Submit valid form | New task prepended to `tasks`, `nextId` incremented, `showForm = false` | Task appears at top of list; stat counts update |
| Submit blank title | No change | Modal stays open (no error message shown) |
| Click check button on task | `task.status` toggled between `'הושלמה'` and `'פתוחה'` | Check button turns green; title gains strikethrough; stat counts update |
| Click × delete button | `tasks` replaced with filtered array | Task row removed; stat counts update |
| Change filter `<select>` | `filterStatus` updated | List re-renders via `visibleTasks` getter |
| Click sidebar "Completed" button | `filterStatus = 'הושלמה'` | List shows only completed tasks; sidebar active state does not change |

---

## Data Validation

The application has only one validation check:

```typescript
// app.component.ts line 127
if (!this.draft.title.trim()) return;
```

There is no validation for:
- Due date format or value (empty string is accepted)
- Due date in the past
- Assignee value (any string including empty)
- Duplicate task titles
- Description length
- Project value (the `<select>` restricts input, but only by convention)
- Priority value (the `<select>` restricts input, but only by convention)

The HTML `required` attribute on the title input (template line 85) provides browser-level form validation, but `(ngSubmit)` on the `<form>` element does not check `form.valid` — it calls `addTask()` directly. The `required` attribute will show a browser tooltip on submit if the field is empty, which partly overlaps with the `addTask()` guard. The exact interaction depends on browser behaviour.
