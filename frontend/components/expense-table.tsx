import type { Expense } from "../api/client";
import { formatDate, money } from "./format";
import { Icon } from "./icon";

type Props = { rows: Expense[]; onEdit: (row: Expense) => void; onDelete: (row: Expense) => void };

export function ExpenseTable({ rows, onEdit, onDelete }: Props) {
  return (
    <table className="w-full table-fixed text-left text-sm max-sm:block">
      <caption className="sr-only">Расходы в долларах США</caption>
      <thead className="label max-sm:sr-only">
        <tr className="border-y border-line [&>th]:py-4 [&>th]:font-normal">
          <th scope="col" className="w-1/5">Дата</th>
          <th scope="col" className="w-1/4">Поставщик</th>
          <th scope="col">Заметка</th>
          <th scope="col" className="w-1/5 text-right">Сумма, USD</th>
          <th scope="col" className="w-24"><span className="sr-only">Действия</span></th>
        </tr>
      </thead>
      <tbody className="max-sm:block max-sm:border-t max-sm:border-line">
        {rows.map(row => (
          <tr key={row.id} className="border-b border-line max-sm:grid max-sm:grid-cols-[1fr_auto_auto] max-sm:items-center max-sm:gap-x-2 max-sm:py-4 sm:[&>td]:py-4">
            <td className="text-muted max-sm:col-start-1 max-sm:row-start-2 max-sm:text-xs">
              <time dateTime={row.date}>{formatDate(row.date)}</time>
            </td>
            <td className="pr-3 font-medium wrap-anywhere max-sm:col-start-1 max-sm:row-start-1">{row.vendor}</td>
            <td className="whitespace-pre-wrap text-muted wrap-anywhere max-sm:col-span-3 max-sm:row-start-3 sm:pr-4">
              {row.note || <span className="max-sm:hidden">—</span>}
            </td>
            <td className="text-right text-base font-medium tabular-nums max-sm:col-start-2 max-sm:row-span-2 max-sm:row-start-1">
              {money(row.amount)}
            </td>
            <td className="text-right whitespace-nowrap max-sm:col-start-3 max-sm:row-span-2 max-sm:row-start-1">
              <button type="button" className="icon-button" onClick={() => onEdit(row)}
                title="Изменить расход" aria-label={`Изменить расход: ${row.vendor}, ${money(row.amount)}`}>
                <Icon name="edit" />
              </button>
              <button type="button" className="icon-button" title="Удалить расход" onClick={() => onDelete(row)}
                aria-label={`Удалить расход: ${row.vendor}, ${money(row.amount)}`}>
                <Icon name="trash" />
              </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
