import type { FieldProps } from "./FieldRenderer";

/** Representa grids com linhas independentes e múltiplas colunas booleanas
 *  (ou uma coluna de escolha simples quando colunas representam opções mutuamente excl.).
 *  - grid_sim_nao / grid_sim_nao_naosei: uma escolha por linha (single por linha).
 *  - grid_tem_tratamento / grid_faz_gostaria / grid_conhece_participa: checkboxes independentes por coluna.
 */

interface RowMap {
  [rowId: string]: {
    valor?: number;            // p/ single-col grids
    valores?: number[];         // p/ multi-col grids
    outro_texto?: string;
  };
}

function coerce(value: unknown): RowMap {
  if (!value || typeof value !== "object") return {};
  return { ...(value as RowMap) };
}

const SINGLE_PER_ROW = new Set(["grid_sim_nao", "grid_sim_nao_naosei"]);

export function GridSimNao({ question, value, onChange, readOnly }: FieldProps) {
  const cur = coerce(value);
  const singlePerRow = SINGLE_PER_ROW.has(question.tipo);

  function setSingle(rowId: string, col: number) {
    const row = { ...(cur[rowId] ?? {}) };
    row.valor = col;
    onChange({ ...cur, [rowId]: row });
  }

  function toggleMulti(rowId: string, col: number) {
    const row = { ...(cur[rowId] ?? {}) };
    const vals = Array.isArray(row.valores) ? row.valores.slice() : [];
    const idx = vals.indexOf(col);
    if (idx >= 0) vals.splice(idx, 1);
    else vals.push(col);
    row.valores = vals;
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
                {question.colunas.map((col) => {
                  const checked = singlePerRow
                    ? st.valor === col.valor
                    : Array.isArray(st.valores) && st.valores.includes(col.valor);
                  return (
                    <td key={col.valor} className="p-2 text-center">
                      <input
                        type={singlePerRow ? "radio" : "checkbox"}
                        disabled={readOnly}
                        name={singlePerRow ? `${question.id}__${row.id}` : undefined}
                        checked={checked}
                        onChange={() =>
                          singlePerRow
                            ? setSingle(row.id, col.valor)
                            : toggleMulti(row.id, col.valor)
                        }
                      />
                    </td>
                  );
                })}
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
