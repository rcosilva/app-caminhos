import type { FieldProps } from "./FieldRenderer";

interface RendaValue {
  tipo?: "dia" | "semana" | "mes";
  valor?: number | string;
}

export function RendaComposta({ question, value, onChange, readOnly }: FieldProps) {
  const cur: RendaValue = (value && typeof value === "object" ? { ...(value as RendaValue) } : {});
  return (
    <div className="space-y-2">
      {question.subcampos.map((sub) => {
        const isActive = cur.tipo === sub.id;
        return (
          <label key={sub.id} className="flex items-center gap-2 text-sm">
            <input
              type="radio"
              name={question.id}
              disabled={readOnly}
              checked={isActive}
              onChange={() => onChange({ tipo: sub.id, valor: cur.valor })}
            />
            <span className="w-32">{sub.label}</span>
            <span className="text-gray-500">R$</span>
            <input
              type="number"
              step="0.01"
              min={0}
              disabled={readOnly || !isActive}
              value={isActive ? (cur.valor as string | number | undefined) ?? "" : ""}
              onChange={(e) => onChange({ tipo: sub.id, valor: e.target.value })}
              className="w-32"
            />
          </label>
        );
      })}
    </div>
  );
}
