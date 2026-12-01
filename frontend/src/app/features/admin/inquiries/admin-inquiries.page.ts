import { Component, OnInit, inject, signal } from '@angular/core';
import { Inquiry } from '../../../core/models/admin.model';
import { AdminService } from '../../../core/services/admin.service';
import { ToastService } from '../../../core/services/toast.service';
import { apiError } from '../../../core/utils/api.utils';
import { ItDatePipe } from '../../../shared/pipes/it-date.pipe';

@Component({
  selector: 'app-admin-inquiries-page',
  imports: [ItDatePipe],
  template: `
    <span class="overline">Contatti</span>
    <h1 class="admin-title mt-2">Richieste di informazioni</h1>
    <p class="muted mt-1">Domande inviate dal modulo della Home. Rispondi scrivendo all'email indicata.</p>
    @if (items(); as list) {
      @if (list.length) {
        <div class="inq-list mt-4" data-testid="admin-inquiries-list">
          @for (q of list; track q.id) {
            <article class="card inq" [attr.data-testid]="'admin-inquiry-' + q.id">
              <div class="head">
                <strong>{{ q.name }}</strong>
                <span class="dim">{{ q.created_at | itDate: 'date' }}</span>
              </div>
              <div class="dim mt-1"><a class="link-gold" [href]="'mailto:' + q.email" data-testid="admin-inquiry-email">{{ q.email }}</a>
                @if (q.phone) { · {{ q.phone }} }</div>
              <p class="msg mt-2">{{ q.message }}</p>
            </article>
          }
        </div>
      } @else {
        <div class="empty mt-4" data-testid="admin-inquiries-empty">Nessuna richiesta ricevuta.</div>
      }
    } @else {
      <div class="skeleton mt-4" style="height: 240px"></div>
    }
  `,
  styles: `
    .inq-list { display: grid; gap: 14px; }
    .inq { padding: 20px 22px; }
    .head { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
    .msg { white-space: pre-line; color: var(--text-2); }
  `,
})
export default class AdminInquiriesPage implements OnInit {
  private api = inject(AdminService);
  private toast = inject(ToastService);
  protected items = signal<Inquiry[] | null>(null);

  ngOnInit(): void {
    this.api.inquiries().subscribe({ next: (r) => this.items.set(r), error: (e) => this.toast.error(apiError(e)) });
  }
}
