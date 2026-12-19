import { render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { App } from "../pages/App";
import { AuthProvider } from "../auth/AuthProvider";

test("muestra la pantalla principal del CRM", () => {
  globalThis.fetch = async () => new Response(JSON.stringify([]), { status: 200 });
  render(<AuthProvider><App /></AuthProvider>);
  expect(screen.getByText("Itinera")).toBeTruthy();
});
