import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { authService } from '@/services/authService';
import { tokenStore, extractApiError } from '@/lib/api';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [business, setBusiness] = useState(null);
  const [loading, setLoading] = useState(true);
  const [googleEnabled, setGoogleEnabled] = useState(false);

  const hydrate = useCallback(async () => {
    setLoading(true);
    const access = tokenStore.getAccess();
    if (!access) {
      setUser(null);
      setBusiness(null);
      setLoading(false);
      return;
    }
    try {
      const data = await authService.me();
      setUser(data.user);
      setBusiness(data.business);
    } catch (e) {
      tokenStore.clear();
      setUser(null);
      setBusiness(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    hydrate();
  }, [hydrate]);

  useEffect(() => {
    // Discover whether Google OAuth is enabled (frontend will show button if so)
    authService
      .googleConfig()
      .then((cfg) => setGoogleEnabled(Boolean(cfg.enabled)))
      .catch(() => setGoogleEnabled(false));
  }, []);

  const persistSession = (data) => {
    tokenStore.set({
      access_token: data.tokens.access_token,
      refresh_token: data.tokens.refresh_token,
    });
    setUser(data.user);
    setBusiness(data.business);
  };

  const login = async (email, password) => {
    const data = await authService.login(email, password);
    persistSession(data);
    return data;
  };

  const register = async (payload) => {
    const data = await authService.register(payload);
    persistSession(data);
    return data;
  };

  const completeGoogle = async (code, redirectUri) => {
    const data = await authService.googleCallback(code, redirectUri);
    persistSession(data);
    return data;
  };

  const logout = async () => {
    const refresh = tokenStore.getRefresh();
    try {
      await authService.logout(refresh);
    } catch (_) {
      // ignore
    }
    tokenStore.clear();
    setUser(null);
    setBusiness(null);
  };

  const value = useMemo(
    () => ({
      user,
      business,
      loading,
      googleEnabled,
      isAuthenticated: !!user,
      login,
      register,
      logout,
      completeGoogle,
      hydrate,
      extractApiError,
    }),
    [user, business, loading, googleEnabled, hydrate],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used inside <AuthProvider>');
  return ctx;
}
