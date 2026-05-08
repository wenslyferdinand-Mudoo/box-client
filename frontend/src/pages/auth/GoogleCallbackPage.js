import React, { useEffect, useRef, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Loader2 } from 'lucide-react';
import { toast } from 'sonner';
import { useAuth } from '@/context/AuthContext';
import { BrandMark } from '@/components/brand/BrandMark';

// REMINDER: DO NOT HARDCODE THE URL, OR ADD ANY FALLBACKS OR REDIRECT URLS, THIS BREAKS THE AUTH
export default function GoogleCallbackPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const { completeGoogle, extractApiError } = useAuth();
  const [error, setError] = useState(null);
  const ranRef = useRef(false);

  useEffect(() => {
    if (ranRef.current) return;
    ranRef.current = true;

    const code = params.get('code');
    const stateRecv = params.get('state');
    const stateSaved = sessionStorage.getItem('bx_google_state');
    const redirectUri = sessionStorage.getItem('bx_google_redirect_uri') || `${window.location.origin}/auth/google`;

    if (!code) {
      setError("Code Google manquant.");
      return;
    }
    if (stateSaved && stateRecv && stateSaved !== stateRecv) {
      setError("État OAuth invalide.");
      return;
    }

    completeGoogle(code, redirectUri)
      .then(() => {
        toast.success('Connecté avec Google');
        sessionStorage.removeItem('bx_google_state');
        sessionStorage.removeItem('bx_google_redirect_uri');
        navigate('/dashboard', { replace: true });
      })
      .catch((err) => setError(extractApiError(err, 'Connexion Google échouée')));
  }, [params, completeGoogle, extractApiError, navigate]);

  return (
    <div className="min-h-screen w-full auth-bg flex items-center justify-center">
      <div className="text-center">
        <BrandMark className="justify-center mb-4" />
        {error ? (
          <div className="glass-card p-6 max-w-md rounded-2xl border border-[hsl(var(--danger))]/30" data-testid="google-callback-error">
            <p className="text-sm text-[hsl(var(--danger))]">{error}</p>
            <button onClick={() => navigate('/auth/login')} className="mt-3 text-sm text-[hsl(var(--accent))] hover:underline">
              Retour connexion
            </button>
          </div>
        ) : (
          <div className="flex items-center gap-2 text-muted-foreground">
            <Loader2 className="h-4 w-4 animate-spin" />
            <span>Connexion en cours…</span>
          </div>
        )}
      </div>
    </div>
  );
}
