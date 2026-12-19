import { useEffect, useState } from "react";
import { clientApi, inquiryApi, reminderApi } from "../api/resources";
import { useAuth } from "../auth/AuthProvider";
import type { Client, Inquiry, Reminder } from "../types";
const labels = { NEW: "Nueva", FOLLOWING_UP: "En seguimiento", WON: "Concretada", LOST: "No concretada" } as const;
export function App() {
  const { user, logout } = useAuth(); const [clients, setClients] = useState<Client[]>([]); const [inquiries, setInquiries] = useState<Inquiry[]>([]); const [reminders, setReminders] = useState<Reminder[]>([]); const [name, setName] = useState(""); const [phone, setPhone] = useState("");
  useEffect(() => { Promise.all([clientApi.list(), inquiryApi.list(), reminderApi.due()]).then(([c, i, r]) => { setClients(c); setInquiries(i); setReminders(r); }); }, []);
  async function createClient(event: React.FormEvent) { event.preventDefault(); const client = await clientApi.create({ full_name: name, phone }); setClients(items => [...items, client]); setName(""); setPhone(""); }
  async function changeStage(id: number, stage: Inquiry["stage"]) { setInquiries(items => items.map(item => item.id === id ? { ...item, stage } : item)); await inquiryApi.changeStage(id, stage); }
  return <main><header><h1>Itinera</h1><span>{user?.username}</span><button onClick={() => void logout()}>Cerrar sesión</button></header><section><h2>Clientes</h2><form onSubmit={createClient}><input aria-label="Nombre completo" required value={name} onChange={event => setName(event.target.value)} /><input aria-label="Teléfono" required value={phone} onChange={event => setPhone(event.target.value)} /><button>Crear cliente</button></form><ul>{clients.map(client => <li key={client.id}>{client.full_name} — {client.phone}</li>)}</ul></section><section><h2>Consultas</h2><ul>{inquiries.map(item => <li key={item.id}>{item.destination} — <select value={item.stage} onChange={event => void changeStage(item.id, event.target.value as Inquiry["stage"])}><option value={item.stage}>{labels[item.stage]}</option>{item.next_stages.map(stage => <option key={stage} value={stage}>{labels[stage]}</option>)}</select></li>)}</ul></section><section><h2>Recordatorios vencidos y de hoy</h2><p>{reminders.length}</p></section></main>;
}
