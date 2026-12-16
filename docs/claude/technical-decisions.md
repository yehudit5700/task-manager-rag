# Technical Decisions

> These are decisions that **can be identified from the code and configuration**.
> The project has no ADRs, comments or commit history that explain *why* they were made. Each entry therefore separates the **observed decision (Fact)** from its **likely rationale (Assumption)**.

---

## TD-1: Angular 20 with standalone components (no NgModules)

- **Fact:** `AppComponent` declares `standalone: true` and imports its dependencies directly ([src/app/app.component.ts:21-22](../../src/app/app.component.ts#L21-L22)). It is bootstrapped with `bootstrapApplication` ([src/main.ts:6](../../src/main.ts#L6)). There is no `AppModule`.
- **Fact:** All Angular packages are on major version 20 ([package.json](../../package.json)).
- **Assumption:** This follows the current Angular CLI defaults. Since Angular 19, standalone is the default, so the explicit `standalone: true` is redundant but harmless.

## TD-2: Single-component, single-file application

- **Fact:** The template, styles, types and logic are all in [src/app/app.component.ts](../../src/app/app.component.ts). There are no child components, services or separate `.html` / `.css` files.
- **Assumption:** This keeps a small teaching project easy to read. The README presents the project as a practice base ([README.md:3](../../README.md#L3), [README.md:23](../../README.md#L23)).

## TD-3: In-memory state only, with no persistence and no backend

- **Fact:** Data lives in component fields with hard-coded seed data ([src/app/app.component.ts:112-122](../../src/app/app.component.ts#L112-L122)). There is no `HttpClient`, no `localStorage` and no API.
- **Fact:** The README states that the data resets on refresh ([README.md:23](../../README.md#L23)).

## TD-4: Zone.js-based change detection

- **Fact:** `zone.js` is imported directly at the top of `main.ts` ([src/main.ts:1](../../src/main.ts#L1)), not through an `angular.json` `polyfills` entry. No `provideZonelessChangeDetection` is configured.
- **Fact:** The code relies on this. `toggleTask` mutates an object in place ([src/app/app.component.ts:134](../../src/app/app.component.ts#L134)), and plain fields are used instead of signals. Both depend on default (Zone-triggered, `CheckAlways`) change detection.

## TD-5: Template-driven forms (`FormsModule` + `ngModel`)

- **Fact:** The filter and the create-task form use `[(ngModel)]` and `(ngSubmit)` ([src/app/app.component.ts:57](../../src/app/app.component.ts#L57), [L92-100](../../src/app/app.component.ts#L92-L100)). `ReactiveFormsModule` is not used.
- **Fact:** Validation is done manually in `addTask()` ([L139](../../src/app/app.component.ts#L139)). The form's validity state (`ngForm.valid`) is not checked.

## TD-6: Legacy structural directives instead of built-in control flow

- **Fact:** The template uses `*ngFor` and `*ngIf` from `CommonModule` ([L66](../../src/app/app.component.ts#L66), [L73](../../src/app/app.component.ts#L73), [L80](../../src/app/app.component.ts#L80), [L91](../../src/app/app.component.ts#L91)).
- **Fact:** In the installed `@angular/common` 20.3.36, `NgForOf` and `NgIf` are marked `@deprecated 20.0`, with the note "Use the `@for` / `@if` block instead. Intent to remove in v22" (`node_modules/@angular/common/common_module.d.d.ts`).
- **Assumption:** The code style comes from older Angular examples and was not updated to the new control flow.

## TD-7: Plain class fields for state (no signals, no RxJS)

- **Fact:** State is held in ordinary public properties. Derived values use a getter (`visibleTasks`) and methods (`countStatus`, `countPriority`) ([L129-133](../../src/app/app.component.ts#L129-L133)). No `signal`, `computed`, `Observable` or `async` pipe is used.

## TD-8: Strongly-typed domain with Hebrew string-literal unions

- **Fact:** `TaskStatus` and `Priority` are union types of Hebrew literals ([L5-6](../../src/app/app.component.ts#L5-L6)). These literals serve as both the internal identifiers and the display text.
- **Fact:** New tasks are built with `Omit<Task, 'id' | 'status'>`, which keeps system-assigned fields out of the form model ([L143](../../src/app/app.component.ts#L143)).
- **Assumption:** The project chose the simplest approach for a Hebrew-only UI, with no separation between value keys and labels and no i18n.

## TD-9: Hebrew, RTL-first UI

- **Fact:** `<html lang="he" dir="rtl">` ([src/index.html:2](../../src/index.html#L2)).
- **Fact:** The date is formatted with locale `he-IL` ([L127](../../src/app/app.component.ts#L127)).
- **Fact:** The CSS is written for RTL. For example, the sidebar has `border-left` and nav items use `text-align:right` ([L107](../../src/app/app.component.ts#L107)).
- **Fact:** Angular i18n (`@angular/localize`) is not used. `enableI18nLegacyMessageIdFormat: false` is set ([tsconfig.json:24](../../tsconfig.json#L24)), but no i18n markup exists.

## TD-10: Inline, minified component styles + minimal global CSS

- **Fact:** Component CSS is written inline as a single compressed line plus media queries ([L106-109](../../src/app/app.component.ts#L106-L109)). It uses default emulated view encapsulation, since no `encapsulation` is set.
- **Fact:** Global CSS ([src/styles.css](../../src/styles.css)) only imports the font, sets `box-sizing` and the page background, and makes form controls inherit the font.
- **Fact:** No CSS framework, no preprocessor (SCSS) and no CSS custom properties are used. Colors are hard-coded hex values.

## TD-11: Responsive design with CSS media queries only

- **Fact:** There are two breakpoints, `max-width:1000px` and `max-width:650px` ([L108](../../src/app/app.component.ts#L108)). Neither the logic nor the template adapts to screen size.

## TD-12: Strict TypeScript and strict Angular template checking

- **Fact:** [tsconfig.json](../../tsconfig.json) sets these options:
  - `strict`
  - `noImplicitOverride`
  - `noPropertyAccessFromIndexSignature`
  - `noImplicitReturns`
  - `noFallthroughCasesInSwitch`
  - `isolatedModules`
- **Fact:** `angularCompilerOptions` sets these options:
  - `strictTemplates`
  - `strictInjectionParameters`
  - `strictInputAccessModifiers`
- **Fact:** Other compiler options: `target: ES2022`, `module: preserve`, `useDefineForClassFields: false`, `experimentalDecorators: true` and `importHelpers: true`. These match the standard Angular CLI scaffold settings.

## TD-13: Modern esbuild-based build system

- **Fact:** The project uses `@angular/build:application` and `@angular/build:dev-server` ([angular.json:13](../../angular.json#L13), [angular.json:35](../../angular.json#L35)), not the older `@angular-devkit/build-angular:browser`.
- **Fact:** Production builds are the default for `ng build`, with optimization and output hashing ([angular.json:22-32](../../angular.json#L22-L32)). The development configuration is the default for `ng serve` ([angular.json:44](../../angular.json#L44)).
- **Fact:** `cli.analytics` is set to `false` ([angular.json:49-51](../../angular.json#L49-L51)).
- **Fact:** No `budgets` are configured in the production configuration.

## TD-14: Client-generated sequential IDs

- **Fact:** IDs come from an incrementing counter, `nextId`, which starts at `5` ([L125](../../src/app/app.component.ts#L125), [L140](../../src/app/app.component.ts#L140)). No UUIDs are used.

## TD-15: Mixed immutable / mutable updates

- **Fact:** `addTask` and `deleteTask` replace the array ([L135](../../src/app/app.component.ts#L135), [L140](../../src/app/app.component.ts#L140)), while `toggleTask` mutates an element ([L134](../../src/app/app.component.ts#L134)).
- **Assumption:** This was not a deliberate design choice. It works only because of the default change-detection strategy (see TD-4).
