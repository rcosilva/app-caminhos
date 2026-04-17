import type { FieldProps } from "./FieldRenderer";

/** Grids com uma escolha por linha entre N colunas mutuamente exclusivas:
 *  grid_freq (4 cols), grid_violencia (3 cols), grid_rating_0_5 (0..5 + 'Não conhece').
 */

interface RowMap {
  [rowId: string]: {
    valor?: number;
    outro_texto?: string;
  };
}

function coerce(value: unknown): RowMap {
  if (!value || typeof value !== "object") return {};
  return { ...(value as RowMap) };
}

export function GridGeneric({ question, value, onChange, readOnly }: FieldProps) {
  const cur = coerce(value);

  function setVal(rowId: string, col: number) {
    const row = { ...(cur[rowId] ?? {}) };
    row.valor = col;
    onChange({ ...cur, [rowId]: row });
  }

  function setOutro(rowId: string, txt: string) {
    const row = { ...(cur[rowId] ?? {}) };
    row.outro_texto = txt;
    onChange({ ...cur, [rowId]: row });
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full border border-gray-200 text-sm">
        <thead className="bg-gray-50">
          <tr>
            <th className="text-left p-2 font-medium">Item</th>
            {question.colunas.map((c) => (
              <th key={c.valor} className="p-2 font-medium text-center">
                {c.label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {question.linhas.map((row, i) => {
            const st = cur[row.id] ?? {};
            return (
              <tr key={row.id} className={i % 2 === 0 ? "bg-white" : "bg-gray-50"}>
                <td className="p-2">
                  {row.label}
                  {row.outro_texto ? (
                    <input
                      type="text"
                      placeholder="Qual?"
                      disabled={readOnly}
                      value={st.outro_texto ?? ""}
                      onChange={(e) => setOutro(row.id, e.target.value)}
                      className="mt-1 w-full"
                    />
                  ) : null}
                </td>
                {question.colunas.map((col) => (
                  <td key={col.valor} className="p-2 text-center">
                    <input
                      type="radio"
                      disabled={readOnly}
                      name={`${question.id}__${row.id}`}
                      checked={st.valor === col.valor}
                      onChange={() => setVal(row.id, col.valor)}
                    />
                  </td>
                ))}
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
