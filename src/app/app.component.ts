import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

type TaskStatus = 'פתוחה' | 'בתהליך' | 'הושלמה';
type Priority = 'נמוכה' | 'בינונית' | 'גבוהה';

interface Task {
  id: number;
  title: string;
  description: string;
  project: string;
  assignee: string;
  status: TaskStatus;
  priority: Priority;
  dueDate: string;
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="app-shell">
      <aside class="sidebar">
        <div class="brand"><span class="brand-mark">✓</span><span>TaskFlow</span></div>
        <p class="nav-caption">סביבת עבודה</p>
        <button class="nav-item active">▦ <span>לוח משימות</span></button>
        <button class="nav-item" (click)="filterStatus = 'הושלמה'">✓ <span>משימות שהושלמו</span></button>
        <div class="sidebar-bottom">
          <div class="avatar">YA</div>
          <div><strong>משתמשת לדוגמה</strong><small>מנהלת מערכת</small></div>
        </div>
      </aside>

      <main class="main">
        <header class="topbar">
          <div><span class="eyebrow">סביבת העבודה שלך</span><h1>לוח המשימות</h1></div>
          <button class="primary-btn" (click)="openNewTask()">＋ משימה חדשה</button>
        </header>

        <section class="welcome">
          <div><h2>בוקר טוב 👋</h2><p>הנה תמונת המצב של הפרויקטים והמשימות שלך.</p></div>
          <div class="date-chip">{{ today }}</div>
        </section>

        <section class="stats">
          <article class="stat-card"><span class="stat-icon purple">▦</span><div><small>סך המשימות</small><strong>{{ tasks.length }}</strong></div></article>
          <article class="stat-card"><span class="stat-icon blue">◷</span><div><small>בתהליך</small><strong>{{ countStatus('בתהליך') }}</strong></div></article>
          <article class="stat-card"><span class="stat-icon green">✓</span><div><small>הושלמו</small><strong>{{ countStatus('הושלמה') }}</strong></div></article>
          <article class="stat-card"><span class="stat-icon orange">!</span><div><small>בעדיפות גבוהה</small><strong>{{ countPriority('גבוהה') }}</strong></div></article>
        </section>

        <section class="content-card">
          <div class="section-heading">
            <div><h2>המשימות שלי</h2><p>ניהול ומעקב אחר המשימות בפרויקטים השונים</p></div>
            <select [(ngModel)]="filterStatus" aria-label="סינון לפי סטטוס">
              <option value="הכל">כל המשימות</option>
              <option value="פתוחה">פתוחות</option>
              <option value="בתהליך">בתהליך</option>
              <option value="הושלמה">הושלמו</option>
            </select>
          </div>

          <div class="task-list">
            <article class="task-row" *ngFor="let task of visibleTasks">
              <div class="task-main">
                <button class="check" [class.checked]="task.status === 'הושלמה'" (click)="toggleTask(task)" aria-label="שינוי סטטוס">✓</button>
                <div><h3 [class.completed]="task.status === 'הושלמה'">{{ task.title }}</h3><p>{{ task.description }}</p></div>
              </div>
              <div class="task-meta"><span class="project-tag">{{ task.project }}</span><span class="priority" [class.high]="task.priority === 'גבוהה'" [class.medium]="task.priority === 'בינונית'">{{ task.priority }}</span><span class="status">{{ task.status }}</span><span class="due">{{ task.dueDate }}</span><button class="delete-btn" (click)="deleteTask(task.id)" aria-label="מחיקת משימה">×</button></div>
            </article>
            <div class="empty" *ngIf="visibleTasks.length === 0">אין משימות להצגה במסנן הנוכחי.</div>
          </div>
        </section>

        <section class="content-card projects-card">
          <div class="section-heading"><div><h2>הפרויקטים שלי</h2><p>התקדמות הפרויקטים הפעילים</p></div></div>
          <div class="project-grid">
            <article class="project-box" *ngFor="let project of projects">
              <div class="project-top"><span class="project-symbol">{{ project.symbol }}</span><span class="project-state">פעיל</span></div>
              <h3>{{ project.name }}</h3><p>{{ project.description }}</p>
              <div class="progress-label"><span>התקדמות</span><strong>{{ project.progress }}%</strong></div>
              <div class="progress-track"><div class="progress-fill" [style.width.%]="project.progress"></div></div>
            </article>
          </div>
        </section>
      </main>
    </div>

    <div class="modal-backdrop" *ngIf="showForm" (click)="closeForm()">
      <form class="task-modal" (ngSubmit)="addTask()" (click)="$event.stopPropagation()">
        <div class="modal-heading"><h2>יצירת משימה חדשה</h2><button type="button" (click)="closeForm()">×</button></div>
        <label>כותרת המשימה<input name="title" [(ngModel)]="draft.title" required placeholder="לדוגמה: הכנת מסמך אפיון"></label>
        <label>תיאור<textarea name="description" [(ngModel)]="draft.description" placeholder="פרטים נוספים על המשימה"></textarea></label>
        <div class="form-grid">
          <label>פרויקט<select name="project" [(ngModel)]="draft.project"><option>מערכת ניהול</option><option>אתר החברה</option><option>תשתיות</option></select></label>
          <label>אחראי<input name="assignee" [(ngModel)]="draft.assignee"></label>
          <label>עדיפות<select name="priority" [(ngModel)]="draft.priority"><option>נמוכה</option><option>בינונית</option><option>גבוהה</option></select></label>
          <label>תאריך יעד<input type="date" name="dueDate" [(ngModel)]="draft.dueDate"></label>
        </div>
        <div class="modal-actions"><button type="button" class="secondary-btn" (click)="closeForm()">ביטול</button><button class="primary-btn" type="submit">שמירת משימה</button></div>
      </form>
    </div>
  `,
  styles: [`
    :host{display:block;min-height:100vh;color:#20243a}.app-shell{display:flex;min-height:100vh;background:#f6f7fb}.sidebar{width:238px;background:#fff;border-left:1px solid #eceef4;padding:30px 20px;display:flex;flex-direction:column;flex-shrink:0}.brand{display:flex;align-items:center;gap:11px;font-size:21px;font-weight:800;color:#252944;margin:0 8px 52px}.brand-mark{display:grid;place-items:center;width:34px;height:34px;border-radius:11px;background:#6558d3;color:#fff}.nav-caption,.eyebrow{font-size:11px;color:#969bb0;font-weight:700;letter-spacing:.5px}.nav-caption{margin:0 10px 14px}.nav-item{border:0;background:transparent;text-align:right;padding:13px 14px;border-radius:10px;color:#777d94;font:inherit;display:flex;gap:12px;align-items:center;margin-bottom:5px;cursor:pointer}.nav-item.active{background:#f0efff;color:#5e52c9;font-weight:700}.sidebar-bottom{margin-top:auto;border-top:1px solid #eff0f5;padding:20px 5px 0;display:flex;align-items:center;gap:10px;font-size:12px}.avatar{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#e9e6ff;color:#5d52c7;font-weight:800}.sidebar-bottom small{display:block;color:#9a9eb0;margin-top:4px}.main{max-width:1450px;width:100%;margin:auto;padding:38px 48px 60px}.topbar,.welcome,.section-heading{display:flex;justify-content:space-between;align-items:center}.topbar h1{font-size:29px;margin:6px 0 0}.primary-btn{border:0;border-radius:9px;background:#6256d1;color:#fff;padding:12px 18px;font:inherit;font-weight:700;cursor:pointer;box-shadow:0 5px 14px #6256d133}.primary-btn:hover{background:#5145bd}.welcome{margin:30px 0 22px;padding:22px 25px;background:linear-gradient(110deg,#eeedff,#f7f6ff);border:1px solid #e9e7ff;border-radius:14px}.welcome h2{font-size:19px;margin:0 0 6px}.welcome p,.section-heading p{color:#8a8fa4;font-size:13px;margin:0}.date-chip{background:#fff;padding:9px 13px;border-radius:8px;color:#777b91;font-size:12px}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:22px}.stat-card,.content-card{background:#fff;border:1px solid #eceef4;border-radius:13px}.stat-card{padding:20px;display:flex;align-items:center;gap:15px}.stat-icon{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-size:20px}.purple{background:#f0edff;color:#685bd4}.blue{background:#eaf3ff;color:#4285d4}.green{background:#e8f8f0;color:#32a477}.orange{background:#fff2e5;color:#df9144}.stat-card small{display:block;color:#9297a9;font-size:12px;margin-bottom:6px}.stat-card strong{font-size:23px}.content-card{padding:24px;margin-bottom:20px}.section-heading{margin-bottom:18px}.section-heading h2{font-size:17px;margin:0 0 6px}.section-heading select,.task-modal select{border:1px solid #e6e8ef;border-radius:8px;padding:9px 12px;background:#fff;color:#555b70;font:inherit;font-size:12px}.task-row{display:flex;justify-content:space-between;align-items:center;gap:18px;padding:17px 0;border-top:1px solid #f0f1f5}.task-main{display:flex;align-items:center;gap:12px;min-width:240px}.check{border:1.5px solid #d9dce7;border-radius:50%;background:#fff;width:23px;height:23px;color:transparent;cursor:pointer;flex-shrink:0}.check.checked{background:#5eaa87;border-color:#5eaa87;color:#fff}.task-main h3{font-size:13px;margin:0 0 5px}.task-main h3.completed{text-decoration:line-through;color:#a4a8b6}.task-main p{font-size:11px;color:#969bad;margin:0}.task-meta{display:flex;align-items:center;gap:17px;font-size:11px;color:#858a9d;white-space:nowrap}.project-tag{background:#f2f1ff;color:#685ed0;border-radius:6px;padding:6px 8px}.priority{padding:5px 8px;border-radius:6px;background:#f0f5fb;color:#6b91bd}.priority.high{background:#fff0ed;color:#d97968}.priority.medium{background:#fff6e9;color:#c58b43}.status{color:#737990}.delete-btn{border:0;background:transparent;color:#b5b8c5;font-size:20px;cursor:pointer}.delete-btn:hover{color:#d45d5d}.empty{text-align:center;color:#969bad;padding:30px}.project-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:15px}.project-box{border:1px solid #eff0f5;border-radius:11px;padding:17px}.project-top{display:flex;justify-content:space-between;align-items:center}.project-symbol{width:35px;height:35px;display:grid;place-items:center;background:#f0efff;color:#6559d0;border-radius:9px}.project-state{font-size:10px;color:#4d9c7b;background:#eaf7f0;padding:5px 8px;border-radius:20px}.project-box h3{font-size:14px;margin:15px 0 6px}.project-box p{font-size:11px;color:#9297a8;margin:0 0 18px}.progress-label{display:flex;justify-content:space-between;font-size:10px;color:#8c91a3;margin-bottom:8px}.progress-label strong{color:#5e57bc}.progress-track{height:6px;background:#f0f0f5;border-radius:10px;overflow:hidden}.progress-fill{height:100%;background:#766bdc;border-radius:10px}.modal-backdrop{position:fixed;inset:0;background:#20243a77;display:grid;place-items:center;padding:20px;z-index:5}.task-modal{width:min(560px,100%);background:#fff;border-radius:16px;padding:25px;box-shadow:0 20px 70px #15182b33}.modal-heading{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}.modal-heading h2{font-size:19px;margin:0}.modal-heading button{border:0;background:transparent;font-size:24px;color:#888;cursor:pointer}.task-modal label{display:block;font-size:12px;color:#62677c;margin-bottom:14px}.task-modal input,.task-modal textarea{display:block;width:100%;box-sizing:border-box;border:1px solid #e5e7ee;border-radius:8px;padding:10px;margin-top:7px;font:inherit;font-size:13px;outline-color:#8b82e6}.task-modal textarea{min-height:75px;resize:vertical}.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}.form-grid input,.form-grid select{width:100%;box-sizing:border-box}.modal-actions{display:flex;justify-content:flex-start;gap:10px;margin-top:10px}.secondary-btn{border:1px solid #e2e4ec;background:#fff;border-radius:9px;padding:11px 17px;color:#6f7488;font:inherit;cursor:pointer}
    @media(max-width:1000px){.main{padding:28px 22px}.sidebar{width:190px}.stats{grid-template-columns:repeat(2,1fr)}.task-row{align-items:flex-start;flex-direction:column}.task-meta{flex-wrap:wrap}}@media(max-width:650px){.sidebar{display:none}.main{padding:22px 14px}.topbar h1{font-size:23px}.stats{gap:9px}.stat-card{padding:13px}.project-grid{grid-template-columns:1fr}.welcome{padding:16px}.task-meta{gap:10px}.content-card{padding:17px}}
  `]
})
export class AppComponent {
  tasks: Task[] = [
    { id: 1, title: 'השלמת מסמך אפיון המערכת', description: 'ריכוז הדרישות והכנת מסמך ראשוני', project: 'מערכת ניהול', assignee: 'יהודית', status: 'בתהליך', priority: 'גבוהה', dueDate: '2026-12-20' },
    { id: 2, title: 'עיצוב מסך הכניסה', description: 'התאמת צבעים, שדות וכפתורי פעולה', project: 'אתר החברה', assignee: 'דניאל', status: 'פתוחה', priority: 'בינונית', dueDate: '2026-12-22' },
    { id: 3, title: 'בדיקת הרשאות משתמשים', description: 'וידוא גישה לפי תפקיד והרשאות', project: 'מערכת ניהול', assignee: 'יהודית', status: 'הושלמה', priority: 'גבוהה', dueDate: '2026-12-12' },
    { id: 4, title: 'עדכון סביבת הפיתוח', description: 'בדיקת תלויות ועדכון הגדרות', project: 'תשתיות', assignee: 'אורי', status: 'בתהליך', priority: 'נמוכה', dueDate: '2026-12-25' }
  ];
  projects = [
    { name: 'מערכת ניהול', description: 'ניהול משימות, משתמשים ותהליכים', progress: 68, symbol: '▦' },
    { name: 'אתר החברה', description: 'אתר תדמית וממשק לקוחות', progress: 42, symbol: '◈' },
    { name: 'תשתיות', description: 'שיפור תהליכי פיתוח ופריסה', progress: 85, symbol: '⚙' }
  ];
  filterStatus = 'הכל';
  showForm = false;
  nextId = 5;
  draft = this.emptyDraft();
  today = new Intl.DateTimeFormat('he-IL', { dateStyle: 'full' }).format(new Date());

  get visibleTasks(): Task[] {
    return this.filterStatus === 'הכל' ? this.tasks : this.tasks.filter(t => t.status === this.filterStatus);
  }
  countStatus(status: TaskStatus): number { return this.tasks.filter(t => t.status === status).length; }
  countPriority(priority: Priority): number { return this.tasks.filter(t => t.priority === priority).length; }
  toggleTask(task: Task): void { task.status = task.status === 'הושלמה' ? 'פתוחה' : 'הושלמה'; }
  deleteTask(id: number): void { this.tasks = this.tasks.filter(t => t.id !== id); }
  openNewTask(): void { this.draft = this.emptyDraft(); this.showForm = true; }
  closeForm(): void { this.showForm = false; }
  addTask(): void {
    if (!this.draft.title.trim()) return;
    this.tasks = [{ ...this.draft, id: this.nextId++, description: this.draft.description.trim(), status: 'פתוחה' }, ...this.tasks];
    this.showForm = false;
  }
  private emptyDraft(): Omit<Task, 'id' | 'status'> {
    return { title: '', description: '', project: 'מערכת ניהול', assignee: '', priority: 'בינונית', dueDate: '' };
  }
}
