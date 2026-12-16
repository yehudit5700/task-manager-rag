# Business Logic

> All logic is in the `AppComponent` class: [src/app/app.component.ts:111-146](../../src/app/app.component.ts#L111-L146).
> There are no services, stores, pipes or utility modules.
> **Fact** = verified in code. **Assumption** = inference.

## 1. Domain values

| Concept | Allowed values (Hebrew → English) | Source |
|---|---|---|
| `TaskStatus` | `פתוחה` → Open, `בתהליך` → In progress, `הושלמה` → Completed | [L5](../../src/app/app.component.ts#L5) |
| `Priority` | `נמוכה` → Low, `בינונית` → Medium, `גבוהה` → High | [L6](../../src/app/app.component.ts#L6) |
| Filter value | any `TaskStatus` or the sentinel `הכל` → All | [L58-61](../../src/app/app.component.ts#L58-L61), [L123](../../src/app/app.component.ts#L123) |
| Project names | `מערכת ניהול` (Management system), `אתר החברה` (Company website), `תשתיות` (Infrastructure) | [L97](../../src/app/app.component.ts#L97), [L118-122](../../src/app/app.component.ts#L118-L122) |

**Fact:** `filterStatus` is declared without a type annotation, so TypeScript infers it as `string` and not as `TaskStatus | 'הכל'` ([L123](../../src/app/app.component.ts#L123)).

## 2. Initial state

| Field | Initial value | Source |
|---|---|---|
| `tasks` | 4 seeded tasks (IDs 1-4) | [L112-117](../../src/app/app.component.ts#L112-L117) |
| `projects` | 3 seeded projects | [L118-122](../../src/app/app.component.ts#L118-L122) |
| `filterStatus` | `'הכל'` | [L123](../../src/app/app.component.ts#L123) |
| `showForm` | `false` | [L124](../../src/app/app.component.ts#L124) |
| `nextId` | `5` (hard-coded as max seed ID + 1) | [L125](../../src/app/app.component.ts#L125) |
| `draft` | `emptyDraft()` | [L126](../../src/app/app.component.ts#L126) |
| `today` | full Hebrew date string at construction time | [L127](../../src/app/app.component.ts#L127) |

## 3. Functions

### 3.1 `get visibleTasks(): Task[]` — [L129-131](../../src/app/app.component.ts#L129-L131)

```ts
return this.filterStatus === 'הכל' ? this.tasks : this.tasks.filter(t => t.status === this.filterStatus);
```
- **Rule:** When the filter is "All", every task is returned. Otherwise only tasks with exactly that status are returned.
- The result keeps the order of `tasks`.
- **Fact:** This is a getter used in the template ([L66](../../src/app/app.component.ts#L66), [L73](../../src/app/app.component.ts#L73)), so it is evaluated on every change-detection cycle. Each evaluation creates a new array when a filter is active.

### 3.2 `countStatus(status: TaskStatus): number` — [L132](../../src/app/app.component.ts#L132)

- Counts the tasks in the full `tasks` array whose `status` matches the argument.
- Used for the "In progress" and "Completed" stat cards ([L49-50](../../src/app/app.component.ts#L49-L50)).
- **Fact:** No stat card shows the count of "Open" tasks.

### 3.3 `countPriority(priority: Priority): number` — [L133](../../src/app/app.component.ts#L133)

- Counts the tasks with the given priority.
- Used only for the "High priority" card ([L51](../../src/app/app.component.ts#L51)).
- **Fact:** The count includes **completed** high-priority tasks. For example, seed task #3 is completed and high priority, so it is counted.

### 3.4 `toggleTask(task: Task): void` — [L134](../../src/app/app.component.ts#L134)

```ts
task.status = task.status === 'הושלמה' ? 'פתוחה' : 'הושלמה';
```

State transitions:

| Before | After |
|---|---|
| `פתוחה` (Open) | `הושלמה` (Completed) |
| `בתהליך` (In progress) | `הושלמה` (Completed) |
| `הושלמה` (Completed) | `פתוחה` (Open) |

- **Fact:** An in-progress task that is completed and then un-completed goes back to **Open**, not to In progress. Its previous status is lost.
- **Fact:** This function **mutates** the task object in place. The other write operations replace the `tasks` array (see §5).
- When a status filter is active, a toggled task may disappear from the visible list right away, because it no longer matches the filter.

### 3.5 `deleteTask(id: number): void` — [L135](../../src/app/app.component.ts#L135)

```ts
this.tasks = this.tasks.filter(t => t.id !== id);
```
- Removes every task with the given ID immutably, by assigning a new array.
- There is no confirmation, no undo, and no check that the ID exists. An unknown ID changes nothing.

### 3.6 `openNewTask(): void` — [L136](../../src/app/app.component.ts#L136)

- Resets `draft` to `emptyDraft()` and sets `showForm = true`.
- **Fact:** The draft is reset every time the modal **opens**, not when it closes. Text typed before a cancel is still in memory until the next open.

### 3.7 `closeForm(): void` — [L137](../../src/app/app.component.ts#L137)

- Sets `showForm = false` and changes nothing else.

### 3.8 `addTask(): void` — [L138-142](../../src/app/app.component.ts#L138-L142)

```ts
if (!this.draft.title.trim()) return;
this.tasks = [{ ...this.draft, id: this.nextId++, description: this.draft.description.trim(), status: 'פתוחה' }, ...this.tasks];
this.showForm = false;
```

Rules:
1. **Validation:** If the title is empty or whitespace-only, the function returns early. The modal stays open and no feedback is shown.
2. **ID assignment:** `nextId` is used and then incremented. IDs are unique within one session and are never reused after deletion.
3. **Status:** A new task always starts as `פתוחה` (Open).
4. **Normalization:** `description` is trimmed. **Fact:** `title` is **not** trimmed when stored, even though it is trimmed for the validation check. `assignee` is not trimmed either.
5. **Ordering:** The new task is **prepended**, so it appears first.
6. **Immutability:** A new `tasks` array is assigned.
7. **Not validated:** project, assignee, priority and due date. An empty `dueDate` and an empty `assignee` are accepted.

### 3.9 `private emptyDraft(): Omit<Task, 'id' | 'status'>` — [L143-145](../../src/app/app.component.ts#L143-L145)

Returns the form defaults:

```ts
{ title: '', description: '', project: 'מערכת ניהול', assignee: '', priority: 'בינונית', dueDate: '' }
```
- The return type excludes `id` and `status`, because the system assigns those in `addTask()`.

## 4. Derived / display logic in the template

| Logic | Location |
|---|---|
| Title gets the `completed` class (strike-through) when the status is Completed | [L69](../../src/app/app.component.ts#L69) |
| The check button gets the `checked` class when the status is Completed | [L68](../../src/app/app.component.ts#L68) |
| Priority badge gets `high` / `medium` classes | [L71](../../src/app/app.component.ts#L71) |
| Empty state shown when `visibleTasks.length === 0` | [L73](../../src/app/app.component.ts#L73) |
| Progress bar width = `project.progress` % | [L84](../../src/app/app.component.ts#L84) |
| The sidebar "Completed tasks" button sets `filterStatus` inline in the template | [L29](../../src/app/app.component.ts#L29) |
| Backdrop click closes the modal; form click is stopped from bubbling | [L91-92](../../src/app/app.component.ts#L91-L92) |

## 5. State-update patterns

| Operation | Pattern |
|---|---|
| `addTask` | Immutable: new array assigned |
| `deleteTask` | Immutable: new array assigned |
| `toggleTask` | **Mutable**: the property on the existing object is changed |
| Filtering | Derived on read (getter); stored state is not changed |

Change detection is Zone.js-based ([src/main.ts:1](../../src/main.ts#L1)), so both patterns update the view.

## 6. Relationships between entities

- **Fact:** Tasks reference projects only through a matching name string. Nothing enforces that the name exists in `projects`.
- **Fact:** Project progress is independent of tasks.
- **Assumption:** The progress figures and the "Active" label are placeholder sample data. They are not intended as computed metrics. The README calls them "sample projects" ([README.md:21](../../README.md#L21)).
