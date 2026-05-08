import React from 'react';
// REMINDER: DO NOT HARDCODE THE URL, OR ADD ANY FALLBACKS OR REDIRECT URLS, THIS BREAKS THE AUTH
import { Button } from '@/components/ui/button';
import { authService } from '@/services/authService';
import { useAuth } from '@/context/AuthContext';
import { toast } from 'sonner';

export function GoogleSignInButton({ label = 'Continuer avec Google' }) {
  const { googleEnabled } = useAuth();

  const handleClick = async () => {
    if (!googleEnabled) {
      toast.message('Google OAuth bientôt disponible', {
        description: "L'administrateur doit configurer les identifiants Google.",
      });
      return;
    }
    try {
      // Build redirect URI from window.location.origin (NEVER hardcode)
      const redirectUri = `${window.location.origin}/auth/google`;
      const { url, state } = await authService.googleAuthorizeUrl(redirectUri);
      sessionStorage.setItem('bx_google_state', state);
      sessionStorage.setItem('bx_google_redirect_uri', redirectUri);
      window.location.href = url;
    } catch (e) {
      toast.error('Impossible de démarrer Google OAuth');
    }
  };

  return (
    <Button
      type="button"
      variant="secondary"
      onClick={handleClick}
      disabled={!googleEnabled}
      className="w-full h-11 bg-[hsl(var(--surface-2))] text-foreground border border-border hover:bg-[hsl(var(--surface-2))]/80"
      data-testid="auth-google-signin-button"
    >
      <GoogleLogo className="mr-2 h-4 w-4" />
      {googleEnabled ? label : `${label} — bientôt disponible`}
    </Button>
  );
}

function GoogleLogo({ className = '' }) {
  return (
    <svg viewBox="0 0 24 24" className={className} aria-hidden="true">
      <path fill="#FFC107" d="M21.35 11.1H12v3.2h5.35c-.5 2.4-2.55 4.2-5.35 4.2-3.2 0-5.8-2.6-5.8-5.8s2.6-5.8 5.8-5.8c1.45 0 2.8.55 3.8 1.45l2.3-2.3C16.7 4.5 14.5 3.5 12 3.5 7.3 3.5 3.5 7.3 3.5 12s3.8 8.5 8.5 8.5c4.85 0 8-3.4 8-8.2 0-.5-.05-.85-.15-1.2z"/>
      <path fill="#FF3D00" d="M3.5 7.5l2.85 2.1C7.05 8.05 9.4 6.7 12 6.7c1.45 0 2.8.55 3.8 1.45l2.3-2.3C16.7 4.5 14.5 3.5 12 3.5 8.4 3.5 5.3 5.6 3.5 7.5z"/>
      <path fill="#4CAF50" d="M12 20.5c2.45 0 4.6-.95 6.1-2.5l-2.8-2.3c-.85.6-1.95.95-3.3.95-2.7 0-4.95-1.75-5.45-4.1l-2.85 2.2C5.25 18.4 8.4 20.5 12 20.5z"/>
      <path fill="#1976D2" d="M21.35 11.1H12v3.2h5.35c-.25 1.2-.85 2.2-1.7 2.95l2.8 2.3c1.85-1.7 2.9-4.2 2.9-7.25 0-.5-.05-.85-.15-1.2z"/>
    </svg>
  );
}
