# Architecture

## Project Structure

```
task-manager-source/
├── angular.json              # Angular CLI workspace and builder configuration
├── package.json              # NPM dependencies and scripts
├── tsconfig.json             # Base TypeScript compiler configuration
├── tsconfig.app.json         # App-specific TypeScript configuration, extends tsconfig.json
├── README.md                 # Project overview (Hebrew)
├── docs/
│   └── kiro/                 # This documentation
└── src/
    ├── main.ts               # Application entry point
    ├── index.html            # Host HTML page
    ├── styles.css            # Global CSS (font import + box-sizing reset)
    └── app/
        └── app.component.ts  # The entire application — one standalone component
```

**Verified:** The `src/app/` directory contains only `app.component.ts`. There are no sub-directories, additional components, services, pipes, directives, routes, or modules (`src/app/` listing confirmed by directory scan).

---

## Application Startup Flow

1. **`src/index.html`** — The browser loads this page. It sets `lang="he"` and `dir="rtl"` for Hebrew right-to-left layout (line 2). The body contains a single `<app-root>` element (line 8).
2. **`src/main.ts`** — Imports `zone.js` (line 1), then calls `bootstrapApplication(AppComponent)` (line 5). No providers array is passed, so the application runs with no injected services.
3. **Angular bootstraps `AppComponent`**, which is a standalone component declared in `src/app/app.component.ts`. Its `selector: 'app-root'` (line 19) matches the host element in `index.html`.
4. **`src/styles.css`** — Loaded globally by the Angular build (declared in `angular.json`, `styles` array). It imports the Heebo font from Google Fonts and applies a universal `box-sizing: border-box` reset.

---

## Main Components and Their Responsibilities

The application consists of a **single component**: `AppComponent` (`src/app/app.component.ts`, line 18).

There are no child components, Angular services, pipes, or directives beyond the two Angular built-ins imported.

### AppComponent responsibilities

| Responsibility | Location |
|---|---|
| Sidebar navigation shell | Template, lines 24–35 |
| Dashboard header and "New Task" button | Template, lines 37–40 |
| Welcome banner with today's date | Template, lines 42–44 |
| Four summary stat cards | Template, lines 46–49 |
| Filtered task list with inline actions | Template, lines 51–69 |
| Projects progress section | Template, lines 71–79 |
| New-task modal form | Template, lines 82–98 |
| All application state (tasks, projects, filters, form) | Class fields, lines 103–115 |
| All business logic (filter, count, toggle, delete, add) | Class methods, lines 117–130 |

### Imported Angular modules

- **`CommonModule`** — provides `*ngFor`, `*ngIf` (line 2). Used in the template for list rendering and conditional display of the modal and the empty-list message.
- **`FormsModule`** — provides `[(ngModel)]` two-way binding (line 3). Used for the status filter `<select>`, and all form fields in the new-task modal.

---

## Data Models and State Management

### Type aliases (lines 4–5)

```typescript
type TaskStatus = 'פתוחה' | 'בתהליך' | 'הושלמה';
// English: 'Open' | 'In Progress' | 'Completed'

type Priority = 'נמוכה' | 'בינונית' | 'גבוהה';
// English: 'Low' | 'Medium' | 'High'
```

Both are string union types. They are enforced by TypeScript at compile time only; there is no runtime validation.

### Task interface (lines 7–16)

```typescript
interface Task {
  id: number;
  title: string;
  description: string;
  project: string;
  assignee: string;
  status: TaskStatus;
  priority: Priority;
  dueDate: string;   // ISO date string "YYYY-MM-DD", no Date object
}
```

### State fields in AppComponent (lines 103–115)

| Field | Type | Initial value | Purpose |
|---|---|---|---|
| `tasks` | `Task[]` | 4 hard-coded tasks | The master task list |
| `projects` | inline object array | 3 hard-coded projects | Projects shown in the progress section |
| `filterStatus` | `string` | `'הכל'` ("All") | Drives the visible task filter |
| `showForm` | `boolean` | `false` | Controls modal visibility |
| `nextId` | `number` | `5` | Auto-increment counter for new task IDs |
| `draft` | `Omit<Task, 'id' \| 'status'>` | `emptyDraft()` result | Holds the new-task form values |
| `today` | `string` | `Intl.DateTimeFormat` output | Formatted current date for the welcome banner |

### Project model (inline object, lines 107–111)

```typescript
{ name: string; description: string; progress: number; symbol: string }
```

The `progress` values (68, 42, 85) are static hard-coded numbers with no connection to the actual task data.

### State management approach

All state is held directly in `AppComponent` class fields. There is no Angular service, no `Signal`-based reactivity, no `BehaviorSubject`, no `NgRx`, and no external state library. Angular's default change detection (zone.js-based dirty checking) re-renders the component whenever a user interaction mutates a field.

**Persistence:** None. All data lives in component memory. A page refresh resets everything to the four seed tasks.

---

## Application Architecture

The architecture is a **single-file, single-component Angular application** using the standalone component API introduced in Angular 14 and stabilised in Angular 17+.

```
Browser
  └── index.html  (RTL, lang="he")
        └── <app-root>  →  AppComponent (standalone)
              ├── Imports: CommonModule, FormsModule
              ├── Template: inlined in @Component decorator
              ├── Styles: inlined in @Component decorator
              └── Class: all state + all logic
```

There is no routing, no lazy loading, no server-side rendering (SSR), and no API layer. The build toolchain is the Angular application builder (`@angular/build:application`, angular.json line 12), which uses esbuild and Vite internally (confirmed by `.angular/cache/20.3.43/.../vite/` cache directories).
