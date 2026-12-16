# Dependencies

> Declared versions come from [package.json](../../package.json).
> Installed versions were read from `node_modules/<pkg>/package.json` at the time of writing, and are resolved by [package-lock.json](../../package-lock.json) (lockfileVersion 3).
> "Used in code" means the package is imported directly by a file under `src/`.

## 1. Runtime dependencies (`dependencies`)

| Package | Declared | Installed | Used in code? | Purpose in this project |
|---|---|---|---|---|
| `@angular/core` | `^20.0.0` | 20.3.36 | **Yes** — `Component` ([src/app/app.component.ts:1](../../src/app/app.component.ts#L1)) | Angular framework core: components, decorators, change detection |
| `@angular/common` | `^20.0.0` | 20.3.36 | **Yes** — `CommonModule` ([src/app/app.component.ts:2](../../src/app/app.component.ts#L2)) | Provides `*ngFor` and `*ngIf`, which the template uses |
| `@angular/forms` | `^20.0.0` | 20.3.36 | **Yes** — `FormsModule` ([src/app/app.component.ts:3](../../src/app/app.component.ts#L3)) | Template-driven forms: `[(ngModel)]` and `(ngSubmit)` |
| `@angular/platform-browser` | `^20.0.0` | 20.3.36 | **Yes** — `bootstrapApplication` ([src/main.ts:3](../../src/main.ts#L3)) | Bootstraps the standalone component in the browser |
| `@angular/compiler` | `^20.0.0` | 20.3.36 | Indirectly | Template compiler, used by the Angular build toolchain |
| `zone.js` | `~0.15.0` | 0.15.1 | **Yes** — `import 'zone.js'` ([src/main.ts:1](../../src/main.ts#L1)) | Triggers Angular's automatic change detection after async events |
| `rxjs` | `~7.8.0` | 7.8.2 | No (no direct import) | Required as a peer dependency of Angular packages |
| `tslib` | `^2.3.0` | 2.9.1 | Indirectly | TypeScript runtime helpers, enabled by `"importHelpers": true` ([tsconfig.json:14](../../tsconfig.json#L14)) |
| `@angular/router` | `^20.0.0` | 20.3.36 | **No** | Declared but never imported, and no routes are provided |
| `@angular/animations` | `^20.0.0` | 20.3.36 | **No** | Declared but never imported, and no animations provider is registered |

## 2. Development dependencies (`devDependencies`)

| Package | Declared | Installed | Purpose |
|---|---|---|---|
| `@angular/cli` | `^20.0.0` | 20.3.43 | The `ng` command used by the `start`, `build` and `test` npm scripts ([package.json:5-9](../../package.json#L5-L9)) |
| `@angular/build` | `^20.0.0` | 20.3.43 | Provides the `@angular/build:application` and `@angular/build:dev-server` builders configured in [angular.json:13](../../angular.json#L13) and [angular.json:35](../../angular.json#L35) |
| `@angular/compiler-cli` | `^20.0.0` | 20.3.36 | Angular AOT compiler; applies the `angularCompilerOptions` in [tsconfig.json:23-28](../../tsconfig.json#L23-L28) |
| `typescript` | `~5.8.0` | 5.8.3 | TypeScript compiler |

## 3. External (non-npm) runtime resources

| Resource | Where | Purpose |
|---|---|---|
| Google Fonts: Heebo (weights 400-800) | `@import url('https://fonts.googleapis.com/...')` in [src/styles.css:1](../../src/styles.css#L1) | UI font for the Hebrew text. Falls back to `Arial, sans-serif` ([src/styles.css:2](../../src/styles.css#L2)) |

The browser fetches this resource at runtime. The page needs network access to `fonts.googleapis.com` and `fonts.gstatic.com` to show the intended font.

## 4. Browser APIs used

| API | Where | Purpose |
|---|---|---|
| `Intl.DateTimeFormat('he-IL', { dateStyle: 'full' })` | [src/app/app.component.ts:127](../../src/app/app.component.ts#L127) | Formats the current date in Hebrew |
| `console.error` | [src/main.ts:7](../../src/main.ts#L7) | Logs bootstrap errors |

## 5. npm scripts

| Script | Command | Notes |
|---|---|---|
| `start` | `ng serve` | Dev server, `development` configuration by default ([angular.json:44](../../angular.json#L44)) |
| `build` | `ng build` | `production` configuration by default ([angular.json:32](../../angular.json#L32)) |
| `test` | `ng test` | **Fact:** `angular.json` has no `test` target and no test framework (Karma/Jasmine/Jest/Vitest) is declared, so this script is not functional as configured |

## 6. Version policy observations

- **Fact:** All Angular packages use caret ranges (`^20.0.0`), which allow any 20.x minor or patch version.
- **Fact:** `rxjs`, `zone.js` and `typescript` use tilde ranges (`~`), which allow patch updates only.
- **Fact:** The installed Angular runtime packages (20.3.36) and tooling packages (`@angular/cli` / `@angular/build`, 20.3.43) are at different patch levels. Both fall within the declared ranges.
