import createClient from "openapi-fetch";
import type { components, paths } from "./schema";

export type Account = components["schemas"]["AccountResponse"];
export type Expense = components["schemas"]["ExpenseResponse"];
export type ExpenseInput = components["schemas"]["ExpenseInput"];

const client = createClient<paths>({
  baseUrl: process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000",
  cache: "no-store",
});

function headers(accountId: number) {
  return { "X-Account-Id": String(accountId) };
}

function failure(status: number) {
  switch (status) {
    case 401: return new Error("Аккаунт недоступен. Обновите страницу.");
    case 404: return new Error("Расход уже удалён или недоступен.");
    case 422: return new Error("Проверьте дату, поставщика и сумму расхода.");
    default: return new Error(`Ошибка сервера (${status}). Попробуйте ещё раз.`);
  }
}

export function errorMessage(error: unknown) {
  if (error instanceof TypeError) return "Нет связи с сервером. Проверьте подключение.";
  return error instanceof Error ? error.message : "Не удалось выполнить запрос.";
}

export async function getAccounts(signal: AbortSignal): Promise<Account[]> {
  const { data, response } = await client.GET("/api/accounts", { signal });
  if (!data) throw failure(response.status);
  return data;
}

export async function getExpenses(accountId: number, signal: AbortSignal): Promise<Expense[]> {
  const { data, response } = await client.GET("/api/expenses", {
    headers: headers(accountId), signal,
  });
  if (!data) throw failure(response.status);
  return data;
}

export async function createExpense(accountId: number, body: ExpenseInput): Promise<Expense> {
  const { data, response } = await client.POST("/api/expenses", {
    headers: headers(accountId), body,
  });
  if (!data) throw failure(response.status);
  return data;
}

export async function updateExpense(accountId: number, id: number, body: ExpenseInput): Promise<Expense> {
  const { data, response } = await client.PUT("/api/expenses/{id}", {
    headers: headers(accountId), params: { path: { id } }, body,
  });
  if (!data) throw failure(response.status);
  return data;
}

export async function deleteExpense(accountId: number, id: number): Promise<void> {
  const { response } = await client.DELETE("/api/expenses/{id}", {
    headers: headers(accountId), params: { path: { id } },
  });
  if (!response.ok) throw failure(response.status);
}
