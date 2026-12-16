# Dependencies

All version information is taken directly from `package.json`. Installed versions may differ (a `package-lock.json` exists but resolved version details inside it were not read for this analysis — see note at end).

---

## Runtime Dependencies

### `@angular/core` `^20.0.0`

The core Angular framework. Provides the `@Component` decorator, `bootstrapApplication`, dependency injection, and change detection.

**Actual usage:** `@Component` decorator is applied to `AppComponent` (`app.component.ts` line 18). `bootstrapApplication` is called in `main.ts` line 5.

---

### `@angular/common` `^20.0.0`

Angular common utilities. Provides `CommonModule`, which bundles `NgIf`, `NgFor`, `AsyncPipe`, date/currency pipes, and other built-in directives.

**Actual usage:** Imported in `AppComponent`'s `imports` array (`app.component.ts` line 21). The template uses `*ngFor` (task list, project grid) and `*ngIf` (modal visibility, empty-state message).

---

### `@angular/forms` `^20.0.0`

Angular reactive and template-driven forms. Provides `FormsModule`, which enables `ngModel` and two-way data binding with `[()]`.

**Actual usage:** Imported in `AppComponent`'s `imports` array (`app.component.ts` line 22). `[(ngModel)]` is used on the status filter `<select>` and all six fields in the new-task modal form.

---

### `@angular/platform-browser` `^20.0.0`

Angular browser platform. Provides `bootstrapApplication` and browser-specific rendering infrastructure.

**Actual usage:** `bootstrapApplication` is imported from this package in `main.ts` line 3.

---

### `@angular/animations` `^20.0.0`

Angular animation system. Provides `BrowserAnimationsModule` and the trigger/state/transition DSL.

**Actual usage:** Listed as a dependency in `package.json` but **not imported or used anywhere** in the application source. No `provideAnimations()`, `BrowserAnimationsModule`, or animation trigger appears in any source file. This is likely included as a standard scaffold dependency.

---

### `@angular/router` `^20.0.0`

Angular client-side routing. Provides `RouterModule`, `Router`, and route configuration.

**Actual usage:** Listed as a dependency in `package.json` but **not imported or used anywhere**. There are no route definitions, no `RouterOutlet`, and no `provideRouter()` call. The sidebar navigation is implemented with plain buttons and direct property mutation, not routes.

---

### `rxjs` `~7.8.0`

Reactive Extensions for JavaScript. Provides `Observable`, `Subject`, operators, and reactive programming primitives.

**Actual usage:** Listed as a dependency but **not directly imported** anywhere in the application source. Angular internals (change detection, `HttpClient`) use RxJS, but the application code itself does not import any RxJS symbols. The `~` prefix pins the minor version to `7.8.x`.

---

### `tslib` `^2.3.0`

TypeScript helper library. Provides shared helper functions (`__extends`, `__assign`, etc.) to avoid duplicating them in every compiled output file.

**Actual usage:** Enabled by `"importHelpers": true` in `tsconfig.json` line 11. The build toolchain uses it; application code does not import it directly.

---

### `zone.js` `~0.15.0`

Angular's change-detection mechanism. Patches browser async APIs (DOM events, setTimeout, fetch, etc.) to notify Angular when asynchronous operations complete, triggering re-renders.

**Actual usage:** Explicitly imported in `main.ts` line 1 (`import 'zone.js'`). This is the standard Angular zone-based bootstrapping approach. The `~0.15.0` prefix pins the patch version range.

---

## Dev Dependencies

### `@angular/cli` `^20.0.0`

The Angular command-line interface. Provides the `ng` command (`ng serve`, `ng build`, `ng test`).

**Usage:** `npm start` → `ng serve`; `npm run build` → `ng build`; `npm test` → `ng test` (`package.json` scripts section).

---

### `@angular/build` `^20.0.0`

The official Angular application builder (esbuild + Vite). Replaces the older `@angular-devkit/build-angular`.

**Usage:** Declared as the builder in `angular.json` lines 11–12 (`"builder": "@angular/build:application"` and `"builder": "@angular/build:dev-server"`). The `.angular/cache/.../vite/` cache directories confirm Vite is active.

---

### `@angular/compiler-cli` `^20.0.0`

The Angular template compiler. Runs at build time (and in the language service) to compile `.html` templates and decorators into JavaScript.

**Usage:** Invoked by the build process. `tsconfig.json` includes `angularCompilerOptions` (lines 20–26) that this tool reads.

---

### `typescript` `~5.8.0`

The TypeScript language compiler. Provides type checking and transpilation.

**Usage:** All source files are `.ts`. `tsconfig.json` targets `ES2022`, uses `strict: true`, `noImplicitOverride`, `noPropertyAccessFromIndexSignature`, `noImplicitReturns`, `noFallthroughCasesInSwitch` (lines 6–10).

---

## Build and Configuration Tools

### `angular.json`

Defines the Angular CLI workspace. Key settings:
- **Builder:** `@angular/build:application` (esbuild-based, not webpack)
- **Entry point:** `src/main.ts`
- **Index HTML:** `src/index.html`
- **Global styles:** `src/styles.css`
- **Production configuration:** `optimization: true`, `outputHashing: 'all'`
- **Development configuration:** `optimization: false`, `sourceMap: true`
- **Default configuration for `ng serve`:** `development`
- **Default configuration for `ng build`:** `production`
- **Analytics:** disabled (`"analytics": false`)

### `tsconfig.json`

Base TypeScript configuration. Notable settings:
- `"strict": true` — enables all strict type checks
- `"noImplicitOverride": true` — requires `override` keyword on overriding methods
- `"noPropertyAccessFromIndexSignature": true` — prevents dot-access on index-signature types
- `"noImplicitReturns": true` — all code paths in non-void functions must return
- `"noFallthroughCasesInSwitch": true` — switch cases must break or return
- `"target": "ES2022"` — compiled output targets modern JavaScript
- `"module": "preserve"` — leaves ES module syntax in place for bundler handling
- `"experimentalDecorators": true` — required for Angular `@Component`, `@NgModule` decorators
- `"useDefineForClassFields": false` — uses TypeScript's legacy class field initialisation (required by Angular decorators)
- `angularCompilerOptions.strictTemplates: true` — template type checking is enabled

### `tsconfig.app.json`

Extends `tsconfig.json`. Sets `"types": []` (no global `@types` auto-inclusion) and specifies `src/main.ts` as the compilation entry.

---

## Note on Installed vs. Declared Versions

`package.json` uses `^20.0.0` for all Angular packages, meaning any `20.x.x` release satisfies the constraint. The `.angular/cache/20.3.43/` directory path indicates that Angular CLI version **20.3.43** was installed at the time the cache was last populated. The exact installed versions of individual packages were not inspected from `package-lock.json` for this analysis.
