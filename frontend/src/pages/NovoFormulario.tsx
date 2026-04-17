import { useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { useFormSchema, useCreateSubmission, usePreviewNumero } from "../api/hooks";
import { FormRenderer } from "../forms/FormRenderer";
import { validateRequired } from "../forms/validators";

export function NovoFormulario() {
  const { tipo } = useParams<{ tipo: string }>();
  const nav = useNavigate();
  const { data: schema, isLoading } = useFormSchema(tipo);
  const { data: previaN } = usePreviewNumero();
  const create = useCreateSubmission();

  const [values, setValues] = useState<Record<string, unknown>>({});
  const [errors, setErrors] = useState<Record<string, string>>({});

  function handleChange(qid: string, val: unknown) {
    setValues((prev) => ({ ...prev, [qid]: val }));
    if (errors[qid]) setErrors((prev) => { const n = { ...prev }; delete n[qid]; return n; });
  }

  async function handleSubmit(status: "submitted" | "draft") {
    if (!schema || !tipo) return;
    if (status === "submitted") {
      const errs = validateRequired(schema, values);
      if (Object.keys(errs).length > 0) {
        setErrors(errs);
        window.scrollTo({ top: 0, behavior: "smooth" });
        return;
      }
    }
    try {
      const sub = await create.mutateAsync({ tipo_instrumento: tipo, payload: values, status });
      nav(`/submissions/${sub.id}`);
    } catch (e: unknown) {
      const err = e as { detail?: unknown };
      alert("Erro ao salvar: " + JSON.stringify(err?.detail ?? e));
    }
  }

  if (isLoading) return <div className="p-4 text-gray-500">Carregando formulário…</div>;
  if (!schema) return <div className="p-4 text-red-600">Instrumento não encontrado.</div>;

  const errCount = Object.keys(errors).length;

  return (
    <div className="max-w-4xl mx-auto">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-xl font-bold text-gray-900">{schema.titulo}</h2>
          <p className="text-sm text-gray-500">
            Instrumento {tipo}
            {previaN ? ` · Próximo número: ${previaN.proximo_numero}` : ""}
          </p>
        </div>
        <button className="btn-secondary" onClick={() => nav(-1)}>← Voltar</button>
      </div>

      {errCount > 0 ? (
        <div className="mb-4 p-3 bg-red-50 border border-red-300 rounded text-sm text-red-700">
          {errCount} campo(s) obrigatório(s) não preenchido(s). Corrija antes de enviar.
        </div>
      ) : null}

      <FormRenderer
        schema={schema}
        values={values}
        onChange={handleChange}
      />

      <div className="flex justify-end gap-3 mt-6 py-4 border-t border-gray-200 sticky bottom-0 bg-gray-50">
        <button
          className="btn-secondary"
          onClick={() => handleSubmit("draft")}
          disabled={create.isPending}
        >
          Salvar rascunho
        </button>
        <button
          className="btn-primary"
          onClick={() => handleSubmit("submitted")}
          disabled={create.isPending}
        >
          {create.isPending ? "Enviando…" : "Confirmar envio"}
        </button>
      </div>
    </div>
  );
}
