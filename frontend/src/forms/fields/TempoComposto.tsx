import type { FieldProps } from "./FieldRenderer";

interface TempoValue {
  [k: string]: number | string | boolean | undefined;
}

export function TempoComposto({ question, value, onChange, readOnly }: FieldProps) {
  const cur: TempoValue = (value && typeof value === "object" ? { ...(value as TempoValue) } : {});
  function set(k: string, v: string) {
    const nx = { ...cur };
    if (v === "") delete nx[k];
    else nx[k] = v;
    onChange(nx);
  }
  function toggleNA(c: boolean) {
    onChange({ ...cur, nao_se_aplica: c });
  }
  return (
    <div className="space-y-2">
      <div className="flex flex-wrap gap-4">
        {question.subcampos.map((sub) => (
          <label key={sub.id} className="flex items-center gap-1 text-sm">
            <input
              type="number"
              min={0}
              step="1"
              disabled={readOnly || !!cur.nao_se_aplica}
              value={(cur[sub.id] as string | number | undefined) ?? ""}
              onChange={(e) => set(sub.id, e.target.value)}
              className="w-20"
            />
            <span>{sub.label}</span>
          </label>
        ))}
      </div>
      {question.nao_se_aplica ? (
        <label className="flex items-center gap-2 text-sm text-gray-600">
          <input
            type="checkbox"
            disabled={readOnly}
            checked={!!cur.nao_se_aplica}
            onChange={(e) => toggleNA(e.target.checked)}
          />
          <span>99. Não se aplica</span>
        </label>
      ) : null}
    </div>
  );
}
