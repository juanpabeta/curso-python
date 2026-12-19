export async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`/api${path}`, { ...init, credentials: "include", headers: { "Content-Type": "application/json", ...init?.headers } });
  if (!response.ok) throw new Error(response.status === 401 ? "Sesión no válida" : "No se pudo completar la operación");
  return response.status === 204 ? (undefined as T) : response.json() as Promise<T>;
}
