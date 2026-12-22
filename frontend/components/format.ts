import type { Expense } from "../api/client";

const dollars = new Intl.NumberFormat("en-US");
const dates = new Intl.DateTimeFormat("ru-RU", {
  day: "2-digit", month: "short", year: "numeric", timeZone: "UTC",
});

export function formatDate(date: string) {
  return dates.format(new Date(date)).replace(/ г\.$/, "");
}

function cents(amount: string) {
  const [whole, fraction = ""] = amount.split(".");
  return BigInt(whole) * 100n + BigInt(fraction.padEnd(2, "0"));
}

function formatCents(value: bigint) {
  return "$" + dollars.format(value / 100n) + "." + String(value % 100n).padStart(2, "0");
}

export function money(amount: string) {
  return formatCents(cents(amount));
}

export function total(expenses: Expense[]) {
  return formatCents(expenses.reduce((sum, expense) => sum + cents(expense.amount), 0n));
}
