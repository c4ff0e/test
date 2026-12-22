"use client";

import { useCallback, useState } from "react";
import { getAccounts, getExpenses, type Account, type Expense } from "../api/client";
import { useList } from "../api/use-list";
import { ExpenseDialog, type ExpenseAction } from "../components/expense-dialog";
import { ExpenseTable } from "../components/expense-table";
import { total } from "../components/format";
import { Header } from "../components/header";
import { Icon } from "../components/icon";

function Message({ text, retry }: { text: string; retry?: () => void }) {
  return (
    <div role={retry ? "alert" : "status"} className="space-y-4 py-16 text-center text-sm text-muted">
      <p>{text}</p>
      {retry && <button className="button secondary text-ink" onClick={retry}>Повторить</button>}
    </div>
  );
}

function AccountExpenses({ account }: { account: Account }) {
  const load = useCallback(
    (signal: AbortSignal) => getExpenses(account.id, signal),
    [account.id],
  );
  const { rows, setRows, error, retry } = useList(load);
  const [dialog, setDialog] = useState<ExpenseAction | null>(null);

  if (error) return <Message text={error} retry={retry} />;
  if (!rows) return <Message text="Загрузка расходов…" />;

  const [dollars, cents] = total(rows).split(".");

  function saveRow(row: Expense) {
    setRows(previous =>
      [row, ...(previous ?? []).filter(item => item.id !== row.id)]
        .sort((a, b) => b.date.localeCompare(a.date) || b.id - a.id)
    );
  }

  return (
    <>
      <section className="flex flex-col items-start justify-between gap-7 pt-12 pb-14 sm:flex-row sm:items-end sm:pt-20 sm:pb-20">
        <div className="min-w-0 max-w-full">
          <h1 className="label">Всего расходов в USD</h1>
          <p aria-live="polite" className="mt-4 text-total leading-none font-medium tracking-display wrap-anywhere">
            {dollars}<span className="text-muted">.{cents}</span>
          </p>
        </div>
        <button className="button primary shrink-0 max-sm:w-full" onClick={() => setDialog({ mode: "new" })}>
          <Icon name="plus" />Добавить расход
        </button>
      </section>
      <section className="pb-16">
        <h2 className="mb-5 flex items-baseline gap-3 text-2xl font-medium tracking-tight">
          Операции <span className="font-mono text-sm text-muted">{rows.length}</span>
        </h2>
        {rows.length ? (
          <ExpenseTable rows={rows}
            onEdit={row => setDialog({ mode: "edit", row })}
            onDelete={row => setDialog({ mode: "delete", row })} />
        ) : (
          <div className="border-y border-line"><Message text="У этого аккаунта пока нет расходов." /></div>
        )}
      </section>
      {dialog && (
        <ExpenseDialog account={account} target={dialog} onClose={() => setDialog(null)}
          onSaved={saveRow} onDeleted={id => setRows(rows.filter(row => row.id !== id))} />
      )}
    </>
  );
}

export default function Home() {
  const { rows: accounts, error, retry } = useList(getAccounts);
  const [selected, setSelected] = useState<number>();
  const current = accounts?.find(account => account.id === selected) ?? accounts?.[0];

  return (
    <>
      <Header accounts={accounts ?? []} current={current} onSelect={setSelected} />
      <main className="page-width">
        {current ? <AccountExpenses key={current.id} account={current} /> : error ? (
          <Message text={error} retry={retry} />
        ) : <Message text={accounts ? "Нет доступных аккаунтов." : "Загрузка аккаунтов…"} />}
      </main>
    </>
  );
}
