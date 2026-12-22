import { useEffect, useState } from "react";
import type { Account } from "../api/client";
import { Icon } from "./icon";

function ThemeSwitch() {
  const [dark, setDark] = useState(false);
  useEffect(() => setDark(document.documentElement.dataset.theme === "dark"), []);

  function toggle() {
    const next = dark ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    setDark(!dark);
    try {
      localStorage.setItem("theme", next);
    } catch {
      // Browsers may disable persistent storage.
    }
  }

  return (
    <button className="icon-button" onClick={toggle} aria-label="Тёмная тема"
      aria-pressed={dark} title={dark ? "Светлая тема" : "Тёмная тема"}>
      <Icon name={dark ? "sun" : "moon"} />
    </button>
  );
}

type Props = {
  accounts: Account[];
  current?: Account;
  onSelect: (id: number) => void;
};

export function Header({ accounts, current, onSelect }: Props) {
  return (
    <header className="border-b border-line">
      <div className="page-width flex h-18 items-center gap-3 sm:h-20 sm:gap-6">
        <div className="mr-auto flex items-center gap-2">
          <svg aria-hidden="true" viewBox="0 0 32 32" className="size-8 fill-ink">
            <path d="M2 5h27l-4 6H2zm0 9h21l-4 6H2zm0 9h15l-4 6H2z" />
          </svg>
          <span className="hidden text-xl font-semibold tracking-tight sm:block">Расходы</span>
        </div>
        {current && (
          <div className="relative min-w-0 focus-within:outline-2 focus-within:outline-offset-2">
            <select className="absolute inset-0 h-full w-full opacity-0" aria-label="Аккаунт"
              value={current.id} onChange={event => onSelect(Number(event.target.value))}>
              {accounts.map(account => <option key={account.id} value={account.id}>{account.name}</option>)}
            </select>
            <div aria-hidden="true" className="pointer-events-none flex min-h-10 items-center gap-2 text-sm font-medium">
              <span className="truncate">{current.name}</span><Icon name="down" />
            </div>
          </div>
        )}
        <div className="h-5 w-px bg-line" />
        <ThemeSwitch />
      </div>
    </header>
  );
}
