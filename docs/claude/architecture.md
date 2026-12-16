# Architecture

> Scope: this document describes the TaskFlow project exactly as it exists in the source tree.
> Statements marked **Fact** are verified directly from the files referenced.
> Statements marked **Assumption** are inferences and are not proven by the code.

## 1. Overview

TaskFlow is a small, client-side-only Angular application for viewing and managing a list of tasks and showing sample project cards. The whole UI is in Hebrew, with a right-to-left (RTL) layout.

- **Fact:** The application is made up of **one standalone Angular component** (`AppComponent`) bootstrapped directly, with no NgModule, no router, no services and no backend calls.
  Source: [src/main.ts](../../src/main.ts), [src/app/app.component.ts](../../src/app/app.component.ts)
- **Fact:** All data lives in memory in component fields, so it is reset when the page reloads. The README says the same.
  Source: [src/app/app.component.ts:112-127](../../src/app/app.component.ts#L112-L127), [README.md:23](../../README.md#L23)

## 2. Project structure

```
task-manager-source/
├── angular.json            # Angular CLI workspace configuration (build / serve targets)
├── package.json            # npm scripts and dependency declarations
├── package-lock.json       # Locked dependency tree (lockfileVersion 3)
├── tsconfig.json           # Base TypeScript + Angular compiler options
├── tsconfig.app.json       # App-specific TS config (entry: src/main.ts)
├── README.md               # Short project description (Hebrew)
└── src/
    ├── index.html          # Host HTML page (lang="he", dir="rtl", <app-root>)
    ├── main.ts             # Bootstrap entry point
    ├── styles.css          # Global styles (font import, resets, background)
    └── app/
        └── app.component.ts  # The only component: template, styles and logic inline
```

**Fact:** No other source files exist under `src/`. There are no `*.spec.ts` test files, no `environments/` folder, no `assets/` or `public/` folder, and no `tsconfig.spec.json`.

Generated or installed folders (`node_modules/`, `.angular/`) are present in the working directory but are not part of the application source.

## 3. Runtime architecture

### 3.1 Bootstrap flow

1. The browser loads [src/index.html](../../src/index.html), which contains the `<app-root></app-root>` host element ([src/index.html:10](../../src/index.html#L10)).
2. The build entry point is `src/main.ts`, set in `angular.json` → `architect.build.options.browser` ([angular.json:15](../../angular.json#L15)).
3. `main.ts` imports `zone.js` directly ([src/main.ts:1](../../src/main.ts#L1)) and then calls `bootstrapApplication(AppComponent)` ([src/main.ts:6-7](../../src/main.ts#L6-L7)).
4. Bootstrap errors are only logged with `console.error` ([src/main.ts:7](../../src/main.ts#L7)).

**Fact:** `bootstrapApplication` is called **without** an `ApplicationConfig` / `providers` argument. This means no router, no `HttpClient`, no animations provider and no other application-level providers are registered.

### 3.2 Component architecture

There is a single component, `AppComponent` ([src/app/app.component.ts:19-146](../../src/app/app.component.ts#L19-L146)):

| Aspect | Value | Reference |
|---|---|---|
| Selector | `app-root` | [L20](../../src/app/app.component.ts#L20) |
| Standalone | `standalone: true` | [L21](../../src/app/app.component.ts#L21) |
| Imports | `CommonModule`, `FormsModule` | [L22](../../src/app/app.component.ts#L22) |
| Template | Inline (`template:`) | [L23-105](../../src/app/app.component.ts#L23-L105) |
| Styles | Inline (`styles:`), minified CSS on one line plus media queries | [L106-109](../../src/app/app.component.ts#L106-L109) |
| Change detection | Default (no `changeDetection` set), Zone.js-based | [L19-110](../../src/app/app.component.ts#L19-L110), [src/main.ts:1](../../src/main.ts#L1) |

The component plays every role at once: it is the layout shell, the view, the state container and the business-logic holder.

### 3.3 Logical UI regions (inside the single template)

| Region | CSS class | Lines |
|---|---|---|
| Sidebar (brand, navigation buttons, sample user) | `.sidebar` | [L25-34](../../src/app/app.component.ts#L25-L34) |
| Top bar (title + "new task" button) | `.topbar` | [L37-40](../../src/app/app.component.ts#L37-L40) |
| Welcome banner with today's date | `.welcome` | [L42-45](../../src/app/app.component.ts#L42-L45) |
| Statistics cards (4) | `.stats` | [L47-52](../../src/app/app.component.ts#L47-L52) |
| Task list with status filter | `.content-card` | [L54-75](../../src/app/app.component.ts#L54-L75) |
| Projects grid | `.projects-card` | [L77-87](../../src/app/app.component.ts#L77-L87) |
| "Create task" modal (conditional) | `.modal-backdrop` / `.task-modal` | [L91-104](../../src/app/app.component.ts#L91-L104) |

### 3.4 Data model

Defined at the top of [src/app/app.component.ts](../../src/app/app.component.ts):

```ts
type TaskStatus = 'פתוחה' | 'בתהליך' | 'הושלמה';   // Open | In progress | Completed
type Priority   = 'נמוכה' | 'בינונית' | 'גבוהה';   // Low | Medium | High

interface Task {
  id: number; title: string; description: string; project: string;
  assignee: string; status: TaskStatus; priority: Priority; dueDate: string;
}
```
Source: [L5-17](../../src/app/app.component.ts#L5-L17)

- **Fact:** Status and priority values are Hebrew string literals. They are used as identifiers in the logic and also as display text.
- **Fact:** Projects have **no declared type or interface**. They are an inline array of object literals `{ name, description, progress, symbol }` ([L118-122](../../src/app/app.component.ts#L118-L122)), so their type is inferred by TypeScript.
- **Fact:** `Task.project` is a free `string` and has no reference to the `projects` array. The only link between them is that the names happen to match.

### 3.5 State

All state is held as public fields on `AppComponent` ([L112-127](../../src/app/app.component.ts#L112-L127)):

| Field | Purpose |
|---|---|
| `tasks: Task[]` | The task list, seeded with 4 sample tasks |
| `projects` | 3 hard-coded sample projects |
| `filterStatus` | Current status filter; `'הכל'` ("All") by default |
| `showForm` | Whether the create-task modal is visible |
| `nextId` | Next ID to assign; starts at `5` |
| `draft` | Two-way-bound form model for the modal |
| `today` | Localized date string, computed once at construction |

Data flows in one place: template events call component methods, the methods change the fields, and Zone.js change detection re-renders the template.

## 4. Build architecture

- **Fact:** The build uses the `@angular/build:application` builder ([angular.json:13](../../angular.json#L13)). The dev server uses `@angular/build:dev-server` ([angular.json:35](../../angular.json#L35)).
- **Fact:** `build` defaults to the `production` configuration (`optimization: true`, `outputHashing: "all"`). `serve` defaults to `development` (`optimization: false`, `sourceMap: true`) ([angular.json:22-44](../../angular.json#L22-L44)).
- **Fact:** There is **no `test` target** in `angular.json`, although `package.json` defines `"test": "ng test"` ([package.json:8](../../package.json#L8)).
- **Fact:** Global styles come only from `src/styles.css` ([angular.json:18-20](../../angular.json#L18-L20)). There is no `assets` configuration.
- **Fact:** `tsconfig.app.json` compiles from the single entry file `src/main.ts` ([tsconfig.app.json:7-9](../../tsconfig.app.json#L7-L9)).

## 5. Architecture diagram

```
index.html  ──>  main.ts  ──bootstrapApplication──>  AppComponent (app-root)
                  │                                     ├─ state: tasks, projects, filterStatus, showForm, draft, nextId, today
                  └─ import 'zone.js'                   ├─ derived: visibleTasks (getter), countStatus(), countPriority()
                                                        ├─ actions: toggleTask, deleteTask, openNewTask, closeForm, addTask
                                                        └─ template: sidebar | topbar | welcome | stats | task list | projects | modal
```

## 6. Assumptions

- **Assumption:** The single-file design is deliberate for a teaching/practice project. The README describes the project as "a base for practice and for creating documentation, not a production system" ([README.md:23](../../README.md#L23)).
- **Assumption:** The unused `@angular/router` and `@angular/animations` dependencies were kept from a standard Angular CLI scaffold. Nothing in the code says why they are there.
