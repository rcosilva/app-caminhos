import type { FieldProps } from "./FieldRenderer";

export function LikertPair({ question, value, onChange, readOnly }: FieldProps) {
  const cur = typeof value === "object" && value !== null ? (value as { valor?: number }) : {};
  return (
    <div className="flex gap-6">
      {question.opcoes.map((op) => (
        <label key={op.valor} className="flex items-center gap-2 cursor-pointer">
          <input
            type="radio"
            disabled={readOnly}
            checked={cur.valor === op.valor}
            onChange={() => onChange({ valor: op.valor })}
          />
          <span>
            {op.valor}. {op.label}
          </span>
        </label>
      ))}
    </div>
  );
}
