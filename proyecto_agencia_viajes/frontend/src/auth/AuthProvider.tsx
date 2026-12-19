import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { authApi } from "../api/resources";
import type { User } from "../types";
type AuthContext = { user: User | null; loading: boolean; login: (username: string, password: string) => Promise<void>; logout: () => Promise<void> };
const Context = createContext<AuthContext | null>(null);
export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null); const [loading, setLoading] = useState(true);
  useEffect(() => { authApi.me().then(setUser).catch(() => setUser(null)).finally(() => setLoading(false)); }, []);
  async function login(username: string, password: string) { await authApi.login(username, password); setUser(await authApi.me()); }
  async function logout() { await authApi.logout(); setUser(null); }
  return <Context.Provider value={{ user, loading, login, logout }}>{children}</Context.Provider>;
}
export function useAuth() { const value = useContext(Context); if (!value) throw new Error("AuthProvider requerido"); return value; }
