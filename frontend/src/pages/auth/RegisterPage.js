import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Loader2, Eye, EyeOff, Check } from 'lucide-react';
import { toast } from 'sonner';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card } from '@/components/ui/card';
import { Separator } from '@/components/ui/separator';

import { useAuth } from '@/context/AuthContext';
import { BrandMark } from '@/components/brand/BrandMark';
import { GoogleSignInButton } from '@/components/auth/GoogleSignInButton';

export default function RegisterPage() {
  const { register, extractApiError } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({ full_name: '', business_name: '', email: '', password: '' });
  const [showPwd, setShowPwd] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const setField = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }));

  const passwordChecks = [
    { label: '8 caractères min.', ok: form.password.length >= 8 },
    { label: 'Une majuscule', ok: /[A-Z]/.test(form.password) },
    { label: 'Un chiffre', ok: /[0-9]/.test(form.password) },
  ];

  const onSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await register({
        email: form.email.trim(),
        password: form.password,
        full_name: form.full_name.trim(),
        business_name: form.business_name.trim() || null,
      });
      toast.success('Compte créé — bienvenue !');
      navigate('/dashboard', { replace: true });
    } catch (err) {
      toast.error(extractApiError(err, 'Inscription impossible'));
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen w-full auth-bg relative overflow-hidden flex flex-col">
      <div className="absolute inset-0 noise-overlay pointer-events-none" aria-hidden="true" />

      <header className="relative z-10 flex items-center justify-between px-6 py-5">
        <BrandMark />
        <Link to="/auth/login" className="text-sm text-muted-foreground hover:text-foreground transition-colors" data-testid="auth-link-to-login">
          J'ai déjà un compte
        </Link>
      </header>

      <main className="relative z-10 flex-1 flex items-center justify-center px-4 pb-10">
        <motion.div
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.35, ease: [0.16, 1, 0.3, 1] }}
          className="w-full max-w-[480px]"
        >
          <Card className="glass-card p-7 rounded-2xl border border-border/70 shadow-[0_18px_60px_rgba(0,0,0,0.6)]">
            <div className="mb-6">
              <h1 className="text-2xl font-semibold tracking-tight" data-testid="register-title">Créer votre compte</h1>
              <p className="text-sm text-muted-foreground mt-1">Démarrez votre CRM en moins de 60 secondes.</p>
            </div>

            <form onSubmit={onSubmit} className="space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="space-y-1.5">
                  <Label htmlFor="full_name" className="text-xs text-muted-foreground">Nom complet</Label>
                  <Input
                    id="full_name" required value={form.full_name} onChange={setField('full_name')}
                    placeholder="Jane Doe"
                    className="h-11 bg-[hsl(var(--surface-0))]"
                    data-testid="auth-fullname-input"
                  />
                </div>
                <div className="space-y-1.5">
                  <Label htmlFor="business_name" className="text-xs text-muted-foreground">Entreprise (optionnel)</Label>
                  <Input
                    id="business_name" value={form.business_name} onChange={setField('business_name')}
                    placeholder="Ma société"
                    className="h-11 bg-[hsl(var(--surface-0))]"
                    data-testid="auth-business-input"
                  />
                </div>
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="email" className="text-xs text-muted-foreground">Email</Label>
                <Input
                  id="email" type="email" autoComplete="email" required
                  value={form.email} onChange={setField('email')}
                  placeholder="vous@entreprise.com"
                  className="h-11 bg-[hsl(var(--surface-0))]"
                  data-testid="auth-email-input"
                />
              </div>
              <div className="space-y-1.5">
                <Label htmlFor="password" className="text-xs text-muted-foreground">Mot de passe</Label>
                <div className="relative">
                  <Input
                    id="password" type={showPwd ? 'text' : 'password'} autoComplete="new-password" required
                    value={form.password} onChange={setField('password')}
                    placeholder="8+ caractères"
                    className="h-11 bg-[hsl(var(--surface-0))] pr-10"
                    data-testid="auth-password-input"
                  />
                  <button
                    type="button"
                    onClick={() => setShowPwd((v) => !v)}
                    className="absolute right-2 top-1/2 -translate-y-1/2 p-1.5 text-muted-foreground hover:text-foreground rounded-md"
                    aria-label={showPwd ? 'Masquer' : 'Afficher'}
                    data-testid="auth-password-toggle"
                  >
                    {showPwd ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                  </button>
                </div>
                <ul className="flex flex-wrap gap-2 mt-2">
                  {passwordChecks.map((c) => (
                    <li
                      key={c.label}
                      className={`flex items-center gap-1.5 text-[11px] px-2 py-1 rounded-md border ${
                        c.ok
                          ? 'border-[hsl(var(--accent))]/30 text-[hsl(var(--accent))] bg-[hsl(var(--accent))]/10'
                          : 'border-border/70 text-muted-foreground'
                      }`}
                    >
                      <Check className="h-3 w-3" /> {c.label}
                    </li>
                  ))}
                </ul>
              </div>
              <Button
                type="submit" disabled={submitting}
                className="w-full h-11 bg-[hsl(var(--accent))] text-[hsl(var(--accent-foreground))] hover:bg-[hsl(var(--accent))]/90 font-medium"
                data-testid="auth-register-submit-button"
              >
                {submitting ? (<><Loader2 className="h-4 w-4 animate-spin mr-2" /> Création…</>) : 'Créer mon compte'}
              </Button>
            </form>

            <div className="my-5 flex items-center gap-3">
              <Separator className="flex-1 bg-border/70" />
              <span className="text-[10px] uppercase tracking-wider text-muted-foreground">ou</span>
              <Separator className="flex-1 bg-border/70" />
            </div>

            <GoogleSignInButton label="S'inscrire avec Google" />

            <p className="text-[11px] text-muted-foreground mt-6 text-center">
              En créant un compte, vous acceptez nos conditions d'utilisation.
            </p>
          </Card>
        </motion.div>
      </main>

      <footer className="relative z-10 px-6 py-4 text-[11px] text-muted-foreground flex justify-between">
        <span>© {new Date().getFullYear()} Box Client</span>
        <span>Production-ready CRM</span>
      </footer>
    </div>
  );
}
