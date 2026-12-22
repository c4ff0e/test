import { useEffect, useRef, useState, type FormEvent } from "react";
import { createExpense, deleteExpense, updateExpense, errorMessage, type Account, type Expense } from "../api/client";
import { formatDate, money } from "./format";
import { Icon } from "./icon";

export type ExpenseAction =
  | { mode: "new" }
  | { mode: "edit" | "delete"; row: Expense };

const titles = { new: "Новый расход", edit: "Изменить расход", delete: "Удалить расход?" };
const actions = { new: "Добавить", edit: "Сохранить", delete: "Удалить" };

type Props = {
  account: Account;
  target: ExpenseAction;
  onClose: () => void;
  onSaved: (row: Expense) => void;
  onDeleted: (id: number) => void;
};

function today() {
  const now = new Date();
  return new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
}

export function ExpenseDialog({ account, target, onClose, onSaved, onDeleted }: Props) {
  const existing = target.mode === "edit" ? target.row : undefined;
  const dialog = useRef<HTMLDialogElement>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const element = dialog.current!;
    element.showModal();
    return () => element.close();
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    setError("");
    setBusy(true);
    try {
      if (target.mode !== "delete") {
        const fields = new FormData(event.currentTarget);
        const vendor = String(fields.get("vendor")).trim();
        const amount = String(fields.get("amount")).trim().replace(",", ".");
        if (!vendor) throw new Error("Укажите поставщика.");
        if (!/^\d{1,10}(\.\d{1,2})?$/.test(amount) || Number(amount) <= 0) {
          throw new Error("Введите сумму от 0,01 до 9 999 999 999,99 USD с точностью до цента.");
        }
        const input = {
          date: String(fields.get("date")),
          vendor, amount, note: String(fields.get("note")).trim() || null,
        };
        const row = existing
          ? await updateExpense(account.id, existing.id, input)
          : await createExpense(account.id, input);
        onSaved(row);
      } else {
        await deleteExpense(account.id, target.row.id);
        onDeleted(target.row.id);
      }
      onClose();
    } catch (reason) {
      setError(errorMessage(reason));
      setBusy(false);
    }
  }

  return (
    <dialog ref={dialog} aria-labelledby="dialog-title" className="w-full max-w-dialog"
      onCancel={event => { event.preventDefault(); if (!busy) onClose(); }}>
      <form onSubmit={submit} className="space-y-6 p-6 sm:p-8">
        <div className="flex items-start justify-between gap-4">
          <div>
            <p className="label">{account.name}</p>
            <h2 id="dialog-title" className="mt-2 text-2xl font-medium tracking-tight">
              {titles[target.mode]}
            </h2>
          </div>
          <button type="button" className="icon-button" aria-label="Закрыть" disabled={busy} onClick={onClose}>
            <Icon name="close" />
          </button>
        </div>
        {target.mode !== "delete" ? (
          <div className="grid gap-5 text-sm">
            <label>Поставщик
              <input className="field" name="vendor" defaultValue={existing?.vendor} required maxLength={255} autoFocus />
            </label>
            <div className="grid gap-4 sm:grid-cols-2">
              <label className="min-w-0">Сумма, USD
                <input className="field" name="amount" defaultValue={existing?.amount} inputMode="decimal" placeholder="0,00" required />
              </label>
              <label className="min-w-0">Дата
                <input className="field" type="date" name="date" defaultValue={existing?.date ?? today()} required max="9999-12-31" />
              </label>
            </div>
            <label>Заметка <span className="text-muted">(необязательно)</span>
              <textarea className="field resize-y" name="note" defaultValue={existing?.note ?? ""} rows={3} />
            </label>
          </div>
        ) : (
          <div className="border-y border-line py-5">
            <p className="flex justify-between gap-4 font-medium">
              <span className="wrap-anywhere">{target.row.vendor}</span>
              <span>{money(target.row.amount)}</span>
            </p>
            <p className="mt-1 text-sm text-muted">{formatDate(target.row.date)}</p>
          </div>
        )}
        {error && <p role="alert" className="text-sm">{error}</p>}
        <div className="flex justify-end gap-3">
          <button className="button secondary" type="button" disabled={busy} onClick={onClose}>Отмена</button>
          <button className="button primary" disabled={busy}>
            {busy ? "Подождите…" : actions[target.mode]}
          </button>
        </div>
      </form>
    </dialog>
  );
}
