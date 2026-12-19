export type User = { id: number; username: string; is_active: boolean };
export type Client = { id: number; full_name: string; phone: string; email: string | null; created_at: string };
export type Companion = { id: number; client_id: number; full_name: string; relationship: string };
export type InquiryStage = "NEW" | "FOLLOWING_UP" | "WON" | "LOST";
export type Inquiry = { id: number; client_id: number; destination: string; tentative_date: string | null; stage: InquiryStage; created_at: string; updated_at: string; next_stages: InquiryStage[] };
export type Interaction = { id: number; client_id: number; author_id: number; kind: "CALL" | "MESSAGE" | "EMAIL" | "VISIT" | "NOTE"; content: string; created_at: string };
export type Reminder = { id: number; client_id: number; inquiry_id: number | null; due_date: string; done: boolean; done_at: string | null };
