# Technical Decisions

Each finding below is labelled **[VERIFIED]** when it is directly observable in the source, or **[INFERRED]** when it is a plausible explanation that cannot be confirmed without additional context (e.g. commit history or developer notes).

---

## 1. Single Standalone Component, No Module System

**[VERIFIED]** The entire application is one `@Component` with `standalone: true` (`app.component.ts` line 20). There is no `NgModule`, no `AppModule`, and no `forRoot()` call. `bootstrapApplication(AppComponent)` in `main.ts` line 5 is the standalone bootstrap API.

**Trade-offs:**
- For a small prototype this keeps the file count minimal — one component, one entry point, done.
- In a production application, one component holding all state, all logic, and all templates would become unmaintainable. There is no code-splitting or lazy loading possible from a single component.
- The standalone API is the modern Angular default (stabilised in Angular 17). Using it here means the code is not carrying legacy `NgModule` boilerplate, which is appropriate for a new project.

---

## 2. All Application Logic in One File

**[VERIFIED]** There are no Angular services, no shared models, no utility files, and no additional components. `app.component.ts` is 471 lines (including inlined template and styles).

**[INFERRED]** This was a deliberate choice for a training/prototype project (the README states the project is a "basis for practice and documentation creation"). Keeping everything in one file reduces onboarding friction for learners.

**Trade-off:** A real task manager would need at minimum a `TaskService` to separate data access from view logic, and child components for the task row, the modal form, and the projects card. The current structure cannot support unit testing of business logic without loading the full component.

---

## 3. In-Memory State, No Persistence

**[VERIFIED]** `tasks` and `projects` are plain class fields (`app.component.ts` lines 103–111). There is no `localStorage`, `sessionStorage`, `IndexedDB`, HTTP, or WebSocket call anywhere in the codebase.

**[VERIFIED — README confirms]** The README explicitly states: "Data is currently saved in browser memory only and resets on refresh." (`README.md`)

**Trade-off:** Zero infrastructure complexity, appropriate for a demo. Any real use requires at minimum `localStorage` integration.

---

## 4. Zone.js-Based Change Detection (Not Signals)

**[VERIFIED]** `main.ts` line 1 explicitly imports `'zone.js'`. `bootstrapApplication` is called without `provideZonelessChangeDetection()`.

**[INFERRED]** Angular 18+ supports zoneless change detection via `provideZonelessChangeDetection()`. Choosing zone.js here is the default for new projects and requires no extra setup. Given the prototype nature of the project, using the default is the simplest path.

**Trade-off:** Zone.js adds a small runtime overhead (~30 KB minified/gzipped) and can cause unexpected re-renders. Signals-based or zoneless apps have more predictable performance, but require more deliberate state management.

---

## 5. Inlined Template and Styles

**[VERIFIED]** The `@Component` decorator at `app.component.ts` line 18 uses `template: \`...\`` and `styles: [\`...\`]` rather than `templateUrl` and `styleUrls`.

**[INFERRED]** This keeps the project to the fewest possible files. For a prototype demoed or submitted as a single artefact, one file is easier to share and review.

**Trade-off:** Inlined templates and styles lack IDE support features (e.g., dedicated HTML syntax highlighting, CSS linting in separate files). The styles block is entirely minified/concatenated, which makes it harder to read and maintain.

---

## 6. TypeScript Strict Mode Enabled

**[VERIFIED]** `tsconfig.json` line 6: `"strict": true`. Additional strictness flags are also enabled: `noImplicitOverride`, `noPropertyAccessFromIndexSignature`, `noImplicitReturns`, `noFallthroughCasesInSwitch` (lines 7–10). Angular template strict mode is on: `strictTemplates: true` (line 25).

**Trade-off:** Strict mode catches more bugs at compile time. The `filterStatus` field typed as `string` rather than `TaskStatus | 'הכל'` is a minor gap, though the TypeScript compiler does not flag it because the template `[(ngModel)]` target is a `string` field — not a `TaskStatus`.

---

## 7. `@angular/build:application` (esbuild + Vite) Instead of Webpack

**[VERIFIED]** `angular.json` line 12 specifies `"builder": "@angular/build:application"`. The `.angular/cache/20.3.43/.../vite/deps/` directory structure confirms the Vite-based dev server is being used.

**Trade-off:** The `@angular/build:application` builder (introduced in Angular 17 as the new default) provides significantly faster builds and dev-server cold starts than the legacy `@angular-devkit/build-angular` webpack builder. For a simple project the difference is negligible in absolute terms, but using the current default toolchain keeps the project aligned with modern Angular practices.

---

## 8. Hard-Coded Seed Data and Project Options

**[VERIFIED]** Four tasks are hard-coded in the class constructor area (`app.component.ts` lines 103–106). Three project objects are hard-coded (lines 107–111). The new-task modal `<select>` for project has three options hard-coded in the template HTML (template lines 88–89) — these are not generated from the `projects` array.

**[INFERRED]** Hard-coded seed data is appropriate for a demo or exercise project. The disconnection between the `projects` array and the form options looks like an oversight rather than a decision — if the projects array were the source of truth for form options, the template would use `*ngFor` over `projects` to generate `<option>` elements.

---

## 9. RTL Layout via HTML `dir="rtl"` Attribute

**[VERIFIED]** `src/index.html` line 2: `<html lang="he" dir="rtl">`. The document-level `dir` attribute propagates to all elements, so the browser applies right-to-left text direction globally without any CSS `direction` overrides in the application.

**Trade-off:** Setting `dir="rtl"` at the `<html>` level is the correct approach for a fully RTL application (Hebrew). Using CSS-only RTL would require `direction: rtl` on every container or a CSS logical property strategy.

---

## 10. `emptyDraft()` Return Type Uses `Omit<Task, 'id' | 'status'>`

**[VERIFIED]** `app.component.ts` line 130: `private emptyDraft(): Omit<Task, 'id' \| 'status'>`.

**Trade-off:** Using `Omit` correctly prevents `id` and `status` from appearing in the draft (they are assigned programmatically in `addTask()`). This is a good use of TypeScript utility types to encode a business constraint in the type system. The constraint is that new tasks never have a user-specified ID or initial status.

---

## 11. No Testing Infrastructure

**[VERIFIED]** `package.json` includes `"test": "ng test"` as a script, but there is no `karma.conf.js`, no `jest.config.js`, no `*.spec.ts` file anywhere in the source. No testing framework is listed in `devDependencies`.

**[INFERRED]** `ng test` would fail or prompt to set up a test runner because no test runner is configured. This is consistent with the project being a prototype rather than production software.

---

## 12. No `provideRouter()` Despite `@angular/router` Being Installed

**[VERIFIED]** `@angular/router` is in `package.json` dependencies, but `main.ts` has no `provideRouter([])` call, and there is no `RouterOutlet` in the template.

**[INFERRED]** `@angular/router` is part of the standard Angular scaffold and was included automatically. It is unused and could be removed from `dependencies` without any effect.
