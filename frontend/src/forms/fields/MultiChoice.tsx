import type { FieldProps } from "./FieldRenderer";

interface MultiValue {
  valores: number[];
  outros_textos?: Record<string, string>;
}

function coerce(value: unknown): MultiValue {
  if (!value) return { valores: [] };
  if (Array.isArray(value)) return { valores: value.map(Number) };
  if (typeof value === "object") {
    const v = value as Record<string, unknown>;
    return {
      valores: Array.isArray(v.valores) ? (v.valores as unknown[]).map(Number) : [],
      outros_textos: (v.outros_textos as Record<string, string> | undefined),
    };
  }
  return { valores: [] };
}

export function MultiChoice({ question, value, onChange, readOnly }: FieldProps) {
  const cur = coerce(value);
  const max = question.max_selecoes ?? null;
  const atMax = max != null && cur.valores.length >= max;

  function toggle(valor: number, outro: boolean) {
    let valores = cur.valores.slice();
    const outros = { ...(cur.outros_textos || {}) };
    if (valores.includes(valor)) {
      valores = valores.filter((v) => v !== valor);
      if (outro) delete outros[String(valor)];
    } else {
      if (max != null && valores.length >= max) return;
      valores.push(valor);
    }
    onChange({ valores, outros_textos: outros });
  }

  function setOutro(valor: number, txt: string) {
    const outros = { ...(cur.outros_textos || {}) };
    outros[String(valor)] = txt;
    onChange({ valores: cur.valores, outros_textos: outros });
  }

  return (
    <div className="space-y-1">
      {max != null ? (
        <div className="text-xs text-gray-500">
          Selecionados {cur.valores.length} / {max}
        </div>
      ) : null}
      {question.opcoes.map((op) => {
        const checked = cur.valores.includes(op.valor);
        const disabled = readOnly || (!checked && atMax);
        return (
          <div key={op.valor}>
            <label
              className={
                "flex items-start gap-2 cursor-pointer " +
                (op.is_sublinhado ? "underline " : "") +
                (disabled && !checked ? "opacity-60" : "")
              }
            >
              <input
                type="checkbox"
                disabled={disabled}
                checked={checked}
                onChange={() => toggle(op.valor, op.outro_texto)}
                className="mt-1"
              />
              <span>
                {op.valor}. {op.label}
              </span>
            </label>
            {checked && op.outro_texto ? (
              <input
                type="text"
                disabled={readOnly}
                placeholder="Qual?"
                value={cur.outros_textos?.[String(op.valor)] ?? ""}
                onChange={(e) => setOutro(op.valor, e.target.value)}
                className="mt-1 ml-6 w-full"
              />
            ) : null}
          </div>
        );
      })}
    </div>
  );
}
