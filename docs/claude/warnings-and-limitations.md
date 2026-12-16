# Warnings and Limitations

> Each item references the exact location in the source code.
> Severity reflects impact **if the project were used beyond its stated purpose**. The README describes it as a practice base and "not a production system" ([README.md:23](../../README.md#L23)).
> **Fact** = verified in code. **Assumption** = inference or likely consequence.

## Severity legend
- **High:** data loss, a broken script or a functional gap that contradicts the documented behavior
- **Medium:** incorrect or misleading behavior, or a maintainability risk
- **Low:** cosmetic issues, polish, or minor code-quality points

---

## 1. Data and persistence

| # | Severity | Issue | Reference |
|---|---|---|---|
| 1.1 | High | **No persistence.** All tasks, including new and changed ones, are lost on page reload. (This is acknowledged in the README.) | [src/app/app.component.ts:112-117](../../src/app/app.component.ts#L112-L117), [README.md:23](../../README.md#L23) |
| 1.2 | Medium | **Delete has no confirmation and no undo.** One click on "×" removes the task permanently. | [L71](../../src/app/app.component.ts#L71), [L135](../../src/app/app.component.ts#L135) |
| 1.3 | Low | `nextId` is hard-coded to `5`. If the seed data changes and the counter is not updated, IDs could collide. | [L125](../../src/app/app.component.ts#L125) |

## 2. Functional limitations

| # | Severity | Issue | Reference |
|---|---|---|---|
| 2.1 | High | **The "In progress" status cannot be set from the UI.** `toggleTask` only switches between Completed and Open. The README lists "change task status" as a feature. | [L134](../../src/app/app.component.ts#L134), [README.md:19](../../README.md#L19) |
| 2.2 | Medium | Completing and then un-completing an in-progress task leaves it as **Open**. The original status is lost. | [L134](../../src/app/app.component.ts#L134) |
| 2.3 | Medium | **Existing tasks cannot be edited.** There is no edit flow. | [src/app/app.component.ts](../../src/app/app.component.ts) |
| 2.4 | Medium | **Project progress and the "Active" label are hard-coded.** They are not derived from tasks and can contradict the task data. | [L81](../../src/app/app.component.ts#L81), [L118-122](../../src/app/app.component.ts#L118-L122) |
| 2.5 | Medium | The project list is defined twice: in the `projects` array and again as hard-coded `<option>`s in the form. Changing one does not update the other. | [L97](../../src/app/app.component.ts#L97), [L118-122](../../src/app/app.component.ts#L118-L122) |
| 2.6 | Low | `assignee` is collected in the form but **never displayed**. | [L98](../../src/app/app.component.ts#L98), [L71](../../src/app/app.component.ts#L71) |
| 2.7 | Low | The due date is shown as a raw `YYYY-MM-DD` string. There is no overdue indication. | [L71](../../src/app/app.component.ts#L71) |
| 2.8 | Low | The "High priority" stat includes completed tasks. | [L51](../../src/app/app.component.ts#L51), [L133](../../src/app/app.component.ts#L133) |
| 2.9 | Low | No stat card shows the number of Open tasks. | [L47-52](../../src/app/app.component.ts#L47-L52) |

## 3. UI / UX issues

| # | Severity | Issue | Reference |
|---|---|---|---|
| 3.1 | Medium | The **"Task board" nav button has no click handler**. After "Completed tasks" is used, the sidebar offers no way back to "All". The user has to use the dropdown. | [L28](../../src/app/app.component.ts#L28) |
| 3.2 | Low | The nav `active` class is static. It always highlights "Task board", even when the completed filter is active. | [L28-29](../../src/app/app.component.ts#L28-L29) |
| 3.3 | Medium | Saving with an empty title **does nothing and shows no message**. The `required` attribute gives no feedback either, because Angular's `FormsModule` adds `novalidate` to forms by default. | [L94](../../src/app/app.component.ts#L94), [L139](../../src/app/app.component.ts#L139) |
| 3.4 | Low | `title` is stored untrimmed, while `description` is trimmed. Leading and trailing spaces in a title are kept. | [L140](../../src/app/app.component.ts#L140) |
| 3.5 | Low | The welcome text "Good morning" is static and ignores the time of day. | [L43](../../src/app/app.component.ts#L43) |
| 3.6 | Low | `today` is computed once, so it goes stale if the page stays open past midnight. | [L127](../../src/app/app.component.ts#L127) |
| 3.7 | Low | The sidebar user ("YA" / "sample user") is hard-coded placeholder content. | [L30-33](../../src/app/app.component.ts#L30-L33) |
| 3.8 | Low | Below 650px the sidebar is hidden with no replacement menu, so the "Completed tasks" shortcut is unavailable on small screens. | [L108](../../src/app/app.component.ts#L108) |
| 3.9 | Low | When a filter is active, toggling a task makes it vanish from the list right away, with no feedback. | [L129-131](../../src/app/app.component.ts#L129-L131), [L134](../../src/app/app.component.ts#L134) |

## 4. Accessibility

| # | Severity | Issue | Reference |
|---|---|---|---|
| 4.1 | Medium | The modal has no `role="dialog"`, no `aria-modal`, no focus trap, no initial focus and no Escape-key handling. | [L91-104](../../src/app/app.component.ts#L91-L104) |
| 4.2 | Low | The modal close "×" button has no `aria-label`. | [L93](../../src/app/app.component.ts#L93) |
| 4.3 | Low | The check-button `aria-label` ("change status") does not say which task it belongs to or what its current state is. | [L68](../../src/app/app.component.ts#L68) |
| 4.4 | Low | Status and priority are partly shown through color. Text labels are also present. *(Contrast was not measured.)* | [L107](../../src/app/app.component.ts#L107) |

## 5. Code quality and maintainability

| # | Severity | Issue | Reference |
|---|---|---|---|
| 5.1 | Medium | **Deprecated APIs:** `*ngFor` and `*ngIf` are marked `@deprecated 20.0` in the installed `@angular/common`, with "intent to remove in v22". Upgrading to Angular 22 would require migrating to `@for` / `@if`. | [L66](../../src/app/app.component.ts#L66), [L73](../../src/app/app.component.ts#L73), [L80](../../src/app/app.component.ts#L80), [L91](../../src/app/app.component.ts#L91) |
| 5.2 | Medium | Everything (layout, state, logic, about 100 lines of template and minified CSS) is in one file. This is hard to scale, test or reuse. | [src/app/app.component.ts](../../src/app/app.component.ts) |
| 5.3 | Medium | Component CSS is minified onto a single line ([L107](../../src/app/app.component.ts#L107)). It is hard to read, diff or review. | [L106-109](../../src/app/app.component.ts#L106-L109) |
| 5.4 | Low | `filterStatus` is inferred as `string`, which weakens type safety around the filter. | [L123](../../src/app/app.component.ts#L123) |
| 5.5 | Low | `projects` has no declared interface. | [L118-122](../../src/app/app.component.ts#L118-L122) |
| 5.6 | Low | Hebrew literals are used as domain identifiers. Renaming a label means changing logic, and translating the UI would require a refactor. | [L5-6](../../src/app/app.component.ts#L5-L6) |
| 5.7 | Low | The state-update style is mixed: immutable for add/delete, mutable for toggle. Switching to `OnPush` or signals would break the toggle. | [L134-140](../../src/app/app.component.ts#L134-L140) |
| 5.8 | Low | `*ngFor` has no `trackBy`. With the array replaced on add and delete, DOM rows may be re-created. *(The performance impact is negligible at this data size.)* | [L66](../../src/app/app.component.ts#L66), [L80](../../src/app/app.component.ts#L80) |
| 5.9 | Low | The `visibleTasks` getter and the `countStatus` / `countPriority` methods run on every change-detection cycle. This is fine for small lists and could become costly with large ones. *(Assumption about scale.)* | [L129-133](../../src/app/app.component.ts#L129-L133) |

## 6. Build, tooling and testing

| # | Severity | Issue | Reference |
|---|---|---|---|
| 6.1 | High | **`npm test` is not functional.** `package.json` defines `"test": "ng test"`, but `angular.json` has no `test` target, there is no test framework dependency, no `tsconfig.spec.json` and no `*.spec.ts` files. | [package.json:8](../../package.json#L8), [angular.json](../../angular.json) |
| 6.2 | Medium | There are **no automated tests** of any kind. | `src/` |
| 6.3 | Low | `@angular/router` and `@angular/animations` are installed but unused. *(Assumption: with tree-shaking they probably do not affect bundle size, but they add install weight.)* | [package.json:11](../../package.json#L11), [package.json:17](../../package.json#L17) |
| 6.4 | Low | No bundle `budgets` are configured for production builds. | [angular.json:22-26](../../angular.json#L22-L26) |
| 6.5 | Low | No linter or formatter configuration (ESLint, Prettier) is present. | project root |
| 6.6 | Low | The README does not state which Node.js version is required ("a supported version"). Angular 20 has specific Node.js requirements. | [README.md:6](../../README.md#L6) |

## 7. Security and privacy

| # | Severity | Issue | Reference |
|---|---|---|---|
| 7.1 | Low | The Google Fonts stylesheet is loaded from a third-party domain on every page load. This sends the user's IP address to Google, and the intended font is missing when offline. | [src/styles.css:1](../../src/styles.css#L1) |
| 7.2 | Info | There is no authentication or authorization. The displayed "system administrator" user is decorative. | [L30-33](../../src/app/app.component.ts#L30-L33) |
| 7.3 | Info | User input is rendered only through Angular interpolation (`{{ }}`), which escapes HTML. No `innerHTML` or `bypassSecurityTrust*` usage was found. | [L69](../../src/app/app.component.ts#L69), [L71](../../src/app/app.component.ts#L71) |

## 8. Upgrade warnings

- **Fact:** The installed Angular typings state that `NgIf` and `NgFor` are intended to be removed in v22 (`node_modules/@angular/common/common_module.d.d.ts`). Angular's `ng generate @angular/core:control-flow` schematic exists for this migration. *(The schematic was not run or verified in this project.)*
- **Assumption:** A future move to zoneless change detection, which newer Angular versions encourage, would require changing `toggleTask` to an immutable update or using signals. Otherwise toggles might not re-render.
