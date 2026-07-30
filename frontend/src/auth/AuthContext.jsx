import { createContext, useContext, useEffect, useState } from "react";

import client, { setAuthToken } from "../api/client.js";

const AuthContext = createContext(null);

const STORAGE_KEY = "nexus.auth.token";

/**
 * There is no login page in this application. Employees are already
 * authenticated by the company's IdP; when they open the CRM, the IdP
 * has redirected them here with a signed token in the URL
 * (?token=...). This provider's only job is:
 *
 *   1. Pick up that token if present (and remove it from the visible
 *      URL so it isn't bookmarked/shared).
 *   2. Otherwise fall back to a token already stored in this browser
 *      session from an earlier redirect.
 *   3. Verify it against the backend (GET /api/auth/me/) and expose
 *      the resulting employee + authorized products to the rest of
 *      the app.
 *
 * If neither is present or the token is rejected, we show a plain
 * "return to the company portal" state rather than a login form —
 * this app never collects credentials itself.
 */
const AuthContext_ = AuthContext;

export function AuthProvider({ children }) {
  const [status, setStatus] = useState("loading"); // loading | authenticated | unauthenticated
  const [employee, setEmployee] = useState(null);

  useEffect(() => {
    async function bootstrap() {
      const url = new URL(window.location.href);
      const tokenFromUrl = url.searchParams.get("token");
      let token = tokenFromUrl;

      if (tokenFromUrl) {
        sessionStorage.setItem(STORAGE_KEY, tokenFromUrl);
        url.searchParams.delete("token");
        window.history.replaceState({}, "", url.pathname + url.search + url.hash);
      } else {
        token = sessionStorage.getItem(STORAGE_KEY);
      }

      if (!token) {
        setStatus("unauthenticated");
        return;
      }

      setAuthToken(token);
      try {
        const { data } = await client.get("/auth/me/");
        setEmployee(data);
        setStatus("authenticated");
      } catch {
        sessionStorage.removeItem(STORAGE_KEY);
        setAuthToken(null);
        setStatus("unauthenticated");
      }
    }

    bootstrap();
  }, []);

  return (
    <AuthContext_.Provider value={{ status, employee }}>{children}</AuthContext_.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
