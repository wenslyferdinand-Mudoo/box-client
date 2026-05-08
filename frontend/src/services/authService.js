import { api } from '@/lib/api';

export const authService = {
  register: (payload) => api.post('/auth/register', payload).then((r) => r.data),
  login: (email, password) => api.post('/auth/login', { email, password }).then((r) => r.data),
  logout: (refresh_token) => api.post('/auth/logout', { refresh_token }).then(() => true),
  me: () => api.get('/auth/me').then((r) => r.data),
  refresh: (refresh_token) => api.post('/auth/refresh', { refresh_token }).then((r) => r.data),
  forgotPassword: (email) => api.post('/auth/forgot-password', { email }).then((r) => r.data),
  resetPassword: (token, new_password) =>
    api.post('/auth/reset-password', { token, new_password }).then((r) => r.data),
  googleConfig: () => api.get('/auth/google/config').then((r) => r.data),
  googleAuthorizeUrl: (redirect_uri) =>
    api.get('/auth/google/authorize-url', { params: { redirect_uri } }).then((r) => r.data),
  googleCallback: (code, redirect_uri) =>
    api.post('/auth/google/callback', { code, redirect_uri }).then((r) => r.data),
};
