import type { FieldProps } from "./FieldRenderer";

interface SingleValue {
  valor: number | null;
  outro_texto?: string;
}

function coerce(value: unknown): SingleValue {
  if (value === null || value === undefined) return { valor: null };
  if (typeof value === "number") return { valor: value };
  if (typeof value === "string") return { valor: Number(value) || null };
  if (typeof value === "object") {
    const v = value as Record<string, unknown>;
    return {
      valor: v.valor == null ? null : Number(v.valor),
      outro_texto: typeof v.outro_texto === "string" ? v.outro_texto : undefined,
    };
  }
  return { valor: null };
}

export function SingleChoice({ question, value, onChange, readOnly }: FieldProps) {
  const cur = coerce(value);
  const selectedOpt = question.opcoes.find((o) => o.valor === cur.valor);
  const needsOutro = selectedOpt?.outro_texto;

  return (
    <div className="space-y-1">
      {question.opcoes.map((op) => {
        const checked = cur.valor === op.valor;
        return (
          <label
            key={op.valor}
            className={
              "flex items-start gap-2 cursor-pointer " +
              (op.is_sublinhado ? "underline" : "")
            }
          >
            <input
              type="radio"
              disabled={readOnly}
              checked={checked}
              onChange={() => onChange({ valor: op.valor })}
              className="mt-1"
            />
            <span>
              {op.valor}. {op.label}
            </span>
          </label>
        );
      })}
      {question.nao_se_aplica ? (
        <label className="flex items-start gap-2 cursor-pointer text-gray-600">
          <input
            type="radio"
            disabled={readOnly}
            checked={cur.valor === 99}
            onChange={() => onChange({ valor: 99 })}
            className="mt-1"
          />
          <span>99. Não se aplica</span>
        </label>
      ) : null}
      {needsOutro ? (
        <input
          type="text"
          disabled={readOnly}
          placeholder="Qual?"
          value={cur.outro_texto ?? ""}
          onChange={(e) =>
            onChange({ valor: cur.valor, outro_texto: e.target.value })
          }
          className="mt-1 w-full"
        />
      ) : null}
    </div>
  );
}
