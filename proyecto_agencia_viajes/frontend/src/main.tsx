import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { AuthProvider, useAuth } from "./auth/AuthProvider";
import { App } from "./pages/App";

function Root() {
  const { user, loading, login } = useAuth();
  if (loading) return <p>Cargando...</p>;
  if (!user) {
    return <form onSubmit={async event => { event.preventDefault(); const data = new FormData(event.currentTarget); await login(String(data.get("username")), String(data.get("password"))); }}>
      <input name="username" required /><input name="password" type="password" required /><button>Ingresar</button>
    </form>;
  }
  return <App />;
}

createRoot(document.getElementById("root")!).render(<StrictMode><AuthProvider><Root /></AuthProvider></StrictMode>);
