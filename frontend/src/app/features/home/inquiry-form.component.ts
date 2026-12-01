import { Component, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { LucideAngularModule } from 'lucide-angular';
import { PublicService } from '../../core/services/public.service';
import { apiError } from '../../core/utils/api.utils';
import { Icons } from '../../shared/icons';

@Component({
  selector: 'app-inquiry-form',
  imports: [ReactiveFormsModule, LucideAngularModule],
  template: `
    @if (sent(); as msg) {
      <div class="sent" data-testid="inquiry-success">
        <div class="ok"><lucide-icon [img]="i.Check" [size]="30" /></div>
        <p class="mt-3">{{ msg }}</p>
        <button type="button" class="btn btn-ghost btn-sm mt-3" (click)="sent.set('')" data-testid="inquiry-new-button">Invia un'altra domanda</button>
      </div>
    } @else {
      <form [formGroup]="form" (ngSubmit)="submit()" class="stack" novalidate data-testid="inquiry-form">
        <div class="row2">
          <label class="field"><span class="label">Nome e cognome <span class="req">*</span></span>
            <input class="input" formControlName="name" [class.invalid]="bad('name')" autocomplete="name" data-testid="inquiry-name-input" />
            @if (bad('name')) { <span class="field-error">Inserisci il tuo nome</span> }
          </label>
          <label class="field"><span class="label">Email <span class="req">*</span></span>
            <input class="input" type="email" formControlName="email" [class.invalid]="bad('email')" autocomplete="email" data-testid="inquiry-email-input" />
            @if (bad('email')) { <span class="field-error">Inserisci un'email valida</span> }
          </label>
        </div>
        <label class="field"><span class="label">Telefono <span class="opt">(opzionale)</span></span>
          <input class="input" type="tel" formControlName="phone" autocomplete="tel" data-testid="inquiry-phone-input" />
        </label>
        <label class="field"><span class="label">La tua domanda <span class="req">*</span></span>
          <textarea class="input" rows="4" formControlName="message" [class.invalid]="bad('message')" data-testid="inquiry-message-input"
                    placeholder="Es. come funziona il tesseramento, quali attività posso seguire…"></textarea>
          @if (bad('message')) { <span class="field-error">Scrivi almeno 10 caratteri</span> }
        </label>
        <input class="hp" formControlName="website" tabindex="-1" autocomplete="off" aria-hidden="true" />
        @if (error()) { <div class="alert alert-error" data-testid="inquiry-error">{{ error() }}</div> }
        <button type="submit" class="btn btn-gold" [disabled]="loading()" data-testid="inquiry-submit-button">
          @if (loading()) { <span class="spinner"></span> } @else { <lucide-icon [img]="i.Send" [size]="16" /> }
          Invia la domanda
        </button>
      </form>
    }
  `,
  styles: `
    :host { position: relative; display: block; }
    .stack { display: grid; gap: 14px; }
    .row2 { display: grid; gap: 14px; @media (min-width: 640px) { grid-template-columns: 1fr 1fr; } }
    textarea.input { resize: vertical; min-height: 110px; }
    .hp { position: absolute; left: -9999px; width: 1px; height: 1px; opacity: 0; }
    .sent { text-align: center; padding: 24px 0; color: var(--text); }
    .ok { width: 64px; height: 64px; margin: 0 auto; border-radius: 50%; display: grid; place-items: center; background: rgba(16,185,129,.12); color: var(--green); border: 1px solid rgba(16,185,129,.4); }
  `,
})
export class InquiryFormComponent {
  private fb = inject(FormBuilder);
  private api = inject(PublicService);
  protected readonly i = Icons;
  protected loading = signal(false);
  protected error = signal('');
  protected sent = signal('');

  protected form = this.fb.nonNullable.group({
    name: ['', [Validators.required, Validators.minLength(2), Validators.maxLength(120)]],
    email: ['', [Validators.required, Validators.email]],
    phone: ['', Validators.maxLength(40)],
    message: ['', [Validators.required, Validators.minLength(10), Validators.maxLength(3000)]],
    website: [''],
  });

  bad(name: 'name' | 'email' | 'message'): boolean {
    const c = this.form.controls[name];
    return c.invalid && (c.touched || c.dirty);
  }

  submit(): void {
    this.form.markAllAsTouched();
    if (this.form.invalid) return;
    this.loading.set(true);
    this.error.set('');
    const v = this.form.getRawValue();
    this.api.sendInquiry({ ...v, phone: v.phone.trim() || null }).subscribe({
      next: (res) => {
        this.loading.set(false);
        this.sent.set(res.message);
        this.form.reset();
      },
      error: (err) => {
        this.loading.set(false);
        this.error.set(apiError(err));
      },
    });
  }
}
