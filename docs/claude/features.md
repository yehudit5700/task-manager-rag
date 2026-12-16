# Features

> All features listed here are implemented in [src/app/app.component.ts](../../src/app/app.component.ts) unless stated otherwise.
> UI text is in Hebrew. English translations are given in parentheses for readability.
> **Fact** = verified in code. **Assumption** = inference. **Not implemented** = suggested by UI/README but absent from the logic.

## Feature summary

| # | Feature | Status | Main references |
|---|---|---|---|
| 1 | Task list display | Implemented | [L65-74](../../src/app/app.component.ts#L65-L74) |
| 2 | Filter tasks by status | Implemented | [L57-62](../../src/app/app.component.ts#L57-L62), [L129-131](../../src/app/app.component.ts#L129-L131) |
| 3 | "Completed tasks" sidebar shortcut | Implemented (partially, see notes) | [L29](../../src/app/app.component.ts#L29) |
| 4 | Create a new task (modal form) | Implemented | [L39](../../src/app/app.component.ts#L39), [L91-104](../../src/app/app.component.ts#L91-L104), [L136-145](../../src/app/app.component.ts#L136-L145) |
| 5 | Toggle task completion | Implemented | [L68](../../src/app/app.component.ts#L68), [L134](../../src/app/app.component.ts#L134) |
| 6 | Delete a task | Implemented | [L71](../../src/app/app.component.ts#L71), [L135](../../src/app/app.component.ts#L135) |
| 7 | Summary statistics cards | Implemented | [L47-52](../../src/app/app.component.ts#L47-L52), [L132-133](../../src/app/app.component.ts#L132-L133) |
| 8 | Projects overview with progress bars | Implemented (static data) | [L77-87](../../src/app/app.component.ts#L77-L87), [L118-122](../../src/app/app.component.ts#L118-L122) |
| 9 | Localized current date | Implemented | [L44](../../src/app/app.component.ts#L44), [L127](../../src/app/app.component.ts#L127) |
| 10 | Empty-state message | Implemented | [L73](../../src/app/app.component.ts#L73) |
| 11 | Responsive layout | Implemented (CSS only) | [L108](../../src/app/app.component.ts#L108) |
| 12 | RTL Hebrew UI | Implemented | [src/index.html:2](../../src/index.html#L2) |

---

## 1. Task list display

- Each task is rendered as an `article.task-row` with `*ngFor="let task of visibleTasks"` ([L66](../../src/app/app.component.ts#L66)).
- Each row shows:
  - a round check button ([L68](../../src/app/app.component.ts#L68))
  - the title, struck through when completed through the `completed` class ([L69](../../src/app/app.component.ts#L69))
  - the description ([L69](../../src/app/app.component.ts#L69))
  - a project tag, a priority badge, the status text, the due date and a delete button ([L71](../../src/app/app.component.ts#L71))
- Priority badges get the CSS classes `high` / `medium`, which give different colors ([L71](../../src/app/app.component.ts#L71)). Low priority uses the default `.priority` style.
- **Fact:** `assignee` is stored on every task but is **not displayed** anywhere in the task list.
- **Fact:** `dueDate` is displayed as a raw string (for example `2026-12-20`) and is not formatted.
- **Fact:** The app starts with 4 sample tasks ([L112-117](../../src/app/app.component.ts#L112-L117)).

## 2. Filter tasks by status

- A `<select>` bound with `[(ngModel)]="filterStatus"` offers these options: All (`הכל`), Open (`פתוחה`), In progress (`בתהליך`), Completed (`הושלמה`) ([L57-62](../../src/app/app.component.ts#L57-L62)).
- The `visibleTasks` getter returns either all tasks or the tasks whose status matches the filter ([L129-131](../../src/app/app.component.ts#L129-L131)).
- The default filter is `'הכל'` (All) ([L123](../../src/app/app.component.ts#L123)).

## 3. Sidebar navigation

- "Task board" button (`לוח משימות`): it always has the `active` class and **has no click handler** ([L28](../../src/app/app.component.ts#L28)). **Fact:** It does nothing when clicked.
- "Completed tasks" button (`משימות שהושלמו`): it sets `filterStatus = 'הושלמה'` ([L29](../../src/app/app.component.ts#L29)). The dropdown updates too, because both use the same field.
- **Fact:** The `active` highlight is static. It does not move to the "Completed tasks" button when that button is used.
- The sidebar footer shows a hard-coded sample user (avatar "YA", "sample user", "system administrator") ([L30-33](../../src/app/app.component.ts#L30-L33)).

## 4. Create a new task

- The "＋ New task" button calls `openNewTask()`. That resets the draft and opens the modal ([L39](../../src/app/app.component.ts#L39), [L136](../../src/app/app.component.ts#L136)).
- Form fields ([L94-100](../../src/app/app.component.ts#L94-L100)):

| Field | Control | Default | Notes |
|---|---|---|---|
| Title | text input, `required` attribute | `''` | Blank or whitespace-only titles are rejected in `addTask()` |
| Description | textarea | `''` | Trimmed on save |
| Project | select: `מערכת ניהול`, `אתר החברה`, `תשתיות` | `מערכת ניהול` | Options are hard-coded in the template |
| Assignee | text input | `''` | Free text |
| Priority | select: Low / Medium / High | `בינונית` (Medium) | |
| Due date | `type="date"` | `''` | Optional |

- Submitting calls `addTask()` ([L92](../../src/app/app.component.ts#L92), [L138-142](../../src/app/app.component.ts#L138-L142)). The new task:
  - gets the next ID
  - always has status `פתוחה` (Open)
  - is placed at the **top** of the list
- The modal can be closed with the "×" button, the "Cancel" button or a click on the backdrop ([L91](../../src/app/app.component.ts#L91), [L93](../../src/app/app.component.ts#L93), [L102](../../src/app/app.component.ts#L102)). Clicks inside the form do not close it, because of `$event.stopPropagation()` ([L92](../../src/app/app.component.ts#L92)).
- **Fact:** If the title is empty, the modal stays open and **no error message** is shown ([L139](../../src/app/app.component.ts#L139)).

## 5. Toggle task completion

- Clicking the check button calls `toggleTask(task)` ([L68](../../src/app/app.component.ts#L68), [L134](../../src/app/app.component.ts#L134)).
- Behavior: a `הושלמה` (Completed) task becomes `פתוחה` (Open). **Any other status**, including `בתהליך` (In progress), becomes `הושלמה` (Completed).
- **Fact / Not implemented:** The README lists "change task status" ([README.md:19](../../README.md#L19)). The UI only supports this toggle, so a task **cannot be set to "In progress"** from the UI. Only the seed data contains in-progress tasks.

## 6. Delete a task

- The "×" button on each row calls `deleteTask(task.id)` ([L71](../../src/app/app.component.ts#L71), [L135](../../src/app/app.component.ts#L135)).
- **Fact:** The task is deleted immediately. There is no confirmation and no undo.

## 7. Summary statistics cards

Four cards ([L47-52](../../src/app/app.component.ts#L47-L52)), all computed from the full `tasks` array and not from the filtered list:

| Card | Expression |
|---|---|
| Total tasks | `tasks.length` |
| In progress | `countStatus('בתהליך')` |
| Completed | `countStatus('הושלמה')` |
| High priority | `countPriority('גבוהה')` |

## 8. Projects overview

- There are 3 project cards, each showing a symbol, the label "פעיל" (Active), the name, the description and a progress bar ([L79-86](../../src/app/app.component.ts#L79-L86)).
- Progress values (68%, 42%, 85%) are **hard-coded** ([L118-122](../../src/app/app.component.ts#L118-L122)). **Fact:** They are not calculated from tasks and do not change when tasks change.
- The "Active" label is hard-coded text ([L81](../../src/app/app.component.ts#L81)).
- **Fact:** Projects cannot be created, edited or deleted.

## 9. Localized date

- `today` is formatted with `Intl.DateTimeFormat('he-IL', { dateStyle: 'full' })` ([L127](../../src/app/app.component.ts#L127)) and shown in the welcome banner ([L44](../../src/app/app.component.ts#L44)).
- The greeting "בוקר טוב 👋" ("Good morning") is static text ([L43](../../src/app/app.component.ts#L43)) and does not depend on the time of day.

## 10. Empty state

- When `visibleTasks` is empty, the message "אין משימות להצגה במסנן הנוכחי" ("No tasks to display for the current filter") is shown ([L73](../../src/app/app.component.ts#L73)).

## 11. Responsive layout

These rules are CSS only ([L108](../../src/app/app.component.ts#L108)):
- **≤ 1000px:** the sidebar narrows to 190px, the stats use 2 columns and task rows stack vertically.
- **≤ 650px:** the sidebar is **hidden**, the project grid becomes 1 column and padding is reduced.

## 12. RTL / Hebrew UI

- `<html lang="he" dir="rtl">` ([src/index.html:2](../../src/index.html#L2)).
- The Heebo font is loaded from Google Fonts ([src/styles.css:1](../../src/styles.css#L1)).

---

## Features NOT present

These features are absent from the code. They are listed only to avoid misunderstandings:

- data persistence (localStorage, backend or API)
- editing an existing task
- routing or multiple pages
- authentication or a real user identity
- search or sorting
- filtering by project, priority or assignee
- due-date or overdue handling
- automated tests
