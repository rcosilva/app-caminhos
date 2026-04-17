import { useMemo } from "react";
import type { FormSchema, Question, Section } from "../api/types";
import { FieldRenderer } from "./fields/FieldRenderer";
import { shouldShowQuestion } from "./validators";

export interface FormRendererProps {
  schema: FormSchema;
  values: Record<string, unknown>;
  onChange: (qid: string, value: unknown) => void;
  suggestions?: Record<string, unknown>;
  readOnly?: boolean;
}

export function FormRenderer({
  schema,
  values,
  onChange,
  suggestions,
  readOnly,
}: FormRendererProps) {
  const skipped = useMemo(() => computeSkipped(schema, values), [schema, values]);

  return (
    <div className="space-y-8">
      {schema.secoes.map((sec) => (
        <SectionView
          key={sec.id}
          section={sec}
          values={values}
          onChange={onChange}
          skipped={skipped}
          suggestions={suggestions}
          readOnly={readOnly}
        />
      ))}
    </div>
  );
}

function SectionView({
  section,
  values,
  onChange,
  skipped,
  suggestions,
  readOnly,
}: {
  section: Section;
  values: Record<string, unknown>;
  onChange: (qid: string, value: unknown) => void;
  skipped: Set<string>;
  suggestions?: Record<string, unknown>;
  readOnly?: boolean;
}) {
  return (
    <section className="border border-gray-200 rounded-lg bg-white p-4 shadow-sm">
      <h2 className="text-lg font-semibold text-brand-700 mb-1">{section.titulo}</h2>
      {section.descricao ? (
        <p className="text-sm text-gray-600 italic mb-4">{section.descricao}</p>
      ) : null}
      <div className="space-y-5">
        {section.questoes.map((q) => {
          if (!shouldShowQuestion(q, values) || skipped.has(q.id)) return null;
          const hasSuggestion = suggestions && q.id in suggestions;
          return (
            <div
              key={q.id}
              className={
                "p-3 rounded " +
                (hasSuggestion
                  ? "bg-yellow-50 border border-yellow-300"
                  : "")
              }
            >
              <FieldRenderer
                question={q}
                value={values[q.id]}
                onChange={(v) => onChange(q.id, v)}
                readOnly={readOnly}
              />
              {hasSuggestion ? (
                <p className="text-xs text-yellow-800 mt-1">
                  Sugestão do Vision — revise antes de confirmar.
                </p>
              ) : null}
            </div>
          );
        })}
      </div>
    </section>
  );
}

/** Aplica skip_to: quando pergunta com skip_to tem valor mapeado,
 *  todas as questões entre ela e o alvo são ocultadas.
 */
function computeSkipped(
  schema: FormSchema,
  values: Record<string, unknown>,
): Set<string> {
  const skipped = new Set<string>();
  const flat: Question[] = schema.secoes.flatMap((s) => s.questoes);
  const idxById = new Map(flat.map((q, i) => [q.id, i] as const));
  for (const q of flat) {
    if (!q.skip_to) continue;
    const raw = values[q.id];
    const key = typeof raw === "number" ? String(raw) : String(raw ?? "");
    const target = q.skip_to[key];
    if (!target) continue;
    const start = idxById.get(q.id);
    const end = idxById.get(target);
    if (start === undefined || end === undefined || end <= start) continue;
    for (let i = start + 1; i < end; i++) skipped.add(flat[i].id);
  }
  return skipped;
}
