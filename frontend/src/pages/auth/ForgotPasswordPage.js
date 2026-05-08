import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Loader2, Mail } from 'lucide-react';
import { toast } from 'sonner';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card } from '@/components/ui/card';
import { authService } from '@/services/authService';
import { useAuth } from '@/context/AuthContext';
import { BrandMark } from '@/components/brand/BrandMark';

export default function ForgotPasswordPage() {
  const { extractApiError } = useAuth();
  const [email, setEmail] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);

  const onSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await authService.forgotPassword(email.trim());
      setDone(true);
      toast.success("Si un compte existe, un lien a été envoyé.");
    } catch (err) {
      toast.error(extractApiError(err));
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
          Retour connexion
        </Link>
      </header>

      <main className="relative z-10 flex-1 flex items-center justify-center px-4 pb-10">
        <motion.div
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.35, ease: [0.16, 1, 0.3, 1] }}
          className="w-full max-w-[440px]"
        >
          <Card className="glass-card p-7 rounded-2xl border border-border/70 shadow-[0_18px_60px_rgba(0,0,0,0.6)]">
            <div className="mb-6">
              <h1 className="text-2xl font-semibold tracking-tight" data-testid="forgot-title">Mot de passe oublié</h1>
              <p className="text-sm text-muted-foreground mt-1">
                Entrez votre email — nous vous enverrons un lien de réinitialisation.
              </p>
            </div>

            {done ? (
              <div className="flex items-start gap-3 rounded-xl border border-border/70 bg-[hsl(var(--surface-1))] p-4" data-testid="forgot-success-card">
                <Mail className="h-5 w-5 text-[hsl(var(--accent))] mt-0.5" />
                <div>
                  <p className="text-sm">Si un compte existe pour <span className="text-foreground">{email}</span>, vous recevrez un email avec les instructions.</p>
                  <p className="text-xs text-muted-foreground mt-1">Pensez à vérifier vos spams.</p>
                </div>
              </div>
            ) : (
              <form onSubmit={onSubmit} className="space-y-4">
                <div className="space-y-1.5">
                  <Label htmlFor="email" className="text-xs text-muted-foreground">Email</Label>
                  <Input
                    id="email" type="email" required
                    value={email} onChange={(e) => setEmail(e.target.value)}
                    placeholder="vous@entreprise.com"
                    className="h-11 bg-[hsl(var(--surface-0))]"
                    data-testid="auth-email-input"
                  />
                </div>
                <Button
                  type="submit" disabled={submitting}
                  className="w-full h-11 bg-[hsl(var(--accent))] text-[hsl(var(--accent-foreground))] hover:bg-[hsl(var(--accent))]/90 font-medium"
                  data-testid="auth-forgot-submit-button"
                >
                  {submitting ? (<><Loader2 className="h-4 w-4 animate-spin mr-2" /> Envoi…</>) : 'Envoyer le lien'}
                </Button>
              </form>
            )}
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
