import type { FieldProps } from "./FieldRenderer";

/** Grid onde o entrevistador marca o 1º e o 2º item preferidos entre várias linhas.
 *  Estrutura no payload: { "1": rowId, "2": rowId, outros_textos?: {rowId: str} }
 */

interface RankValue {
  "1"?: string;
  "2"?: string;
  outros_textos?: Record<string, string>;
}

function coerce(value: unknown): RankValue {
  if (!value || typeof value !== "object") return {};
  return { ...(value as RankValue) };
}

export function GridRank12({ question, value, onChange, readOnly }: FieldProps) {
  const cur = coerce(value);

  function setRank(rank: "1" | "2", rowId: string) {
    const next = { ...cur };
    // clear duplicate rank for same row
    if (cur["1"] === rowId) delete next["1"];
    if (cur["2"] === rowId) delete next["2"];
    next[rank] = rowId;
    onChange(next);
  }

  function clearRank(rank: "1" | "2") {
    const next = { ...cur };
    delete next[rank];
    onChange(next);
  }

  function setOutro(rowId: string, txt: string) {
    const next = { ...cur };
    next.outros_textos = { ...(cur.outros_textos ?? {}), [rowId]: txt };
    onChange(next);
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full border border-gray-200 text-sm">
        <thead className="bg-gray-50">
          <tr>
            <th className="text-left p-2 font-medium">Item</th>
            <th className="p-2 w-16 text-center">1º</th>
            <th className="p-2 w-16 text-center">2º</th>
          </tr>
        </thead>
        <tbody>
          {question.linhas.map((row, i) => {
            const is1 = cur["1"] === row.id;
            const is2 = cur["2"] === row.id;
            return (
              <tr key={row.id} className={i % 2 === 0 ? "bg-white" : "bg-gray-50"}>
                <td className="p-2">
                  {row.label}
                  {row.outro_texto ? (
                    <input
                      type="text"
                      placeholder="Qual?"
                      disabled={readOnly}
                      value={cur.outros_textos?.[row.id] ?? ""}
                      onChange={(e) => setOutro(row.id, e.target.value)}
                      className="mt-1 w-full"
                    />
                  ) : null}
                </td>
                <td className="p-2 text-center">
                  <input
                    type="radio"
                    disabled={readOnly}
                    name={`${question.id}__1`}
                    checked={is1}
                    onChange={() => setRank("1", row.id)}
                    onClick={() => is1 && clearRank("1")}
                  />
                </td>
                <td className="p-2 text-center">
                  <input
                    type="radio"
                    disabled={readOnly}
                    name={`${question.id}__2`}
                    checked={is2}
                    onChange={() => setRank("2", row.id)}
                    onClick={() => is2 && clearRank("2")}
                  />
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
