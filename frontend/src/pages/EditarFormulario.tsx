import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { useSubmission, useFormSchema, useUpdateSubmission } from "../api/hooks";
import { FormRenderer } from "../forms/FormRenderer";
import { validateRequired } from "../forms/validators";
import { PdfViewer } from "../components/PdfViewer";

export function EditarFormulario() {
  const { id } = useParams<{ id: string }>();
  const nav = useNavigate();
  const subId = Number(id);
  const { data: sub, isLoading: subLoading } = useSubmission(subId);
  const { data: schema, isLoading: schemaLoading } = useFormSchema(sub?.tipo_instrumento);
  const update = useUpdateSubmission(subId);

  const [values, setValues] = useState<Record<string, unknown>>({});
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [showPdf, setShowPdf] = useState(true);

  // Pré-preenche com o payload salvo (ou sugestão do Vision)
  useEffect(() => {
    if (sub) setValues({ ...sub.payload });
  }, [sub]);

  // Sugestões do Vision: payload original para destacar campos pré-preenchidos
  const suggestions =
    sub?.scan_pdf_path && sub.payload ? (sub.payload as Record<string, unknown>) : undefined;

  function handleChange(qid: string, val: unknown) {
    setValues((prev) => ({ ...prev, [qid]: val }));
    if (errors[qid]) setErrors((prev) => { const n = { ...prev }; delete n[qid]; return n; });
  }

  async function handleSave(status: "submitted" | "draft") {
    if (!schema || !sub) return;
    if (status === "submitted") {
      const errs = validateRequired(schema, values);
      if (Object.keys(errs).length > 0) {
        setErrors(errs);
        window.scrollTo({ top: 0, behavior: "smooth" });
        return;
      }
    }
    try {
      await update.mutateAsync({
        tipo_instrumento: sub.tipo_instrumento,
        payload: values,
        status,
      });
      nav("/");
    } catch (e: unknown) {
      const err = e as { detail?: unknown };
      alert("Erro ao salvar: " + JSON.stringify(err?.detail ?? e));
    }
  }

  if (subLoading || schemaLoading)
    return <div className="p-4 text-gray-500">Carregando…</div>;
  if (!sub || !schema)
    return <div className="p-4 text-red-600">Registro não encontrado.</div>;

  const hasPdf = !!sub.scan_pdf_path;
  const errCount = Object.keys(errors).length;

  return (
    <div className="max-w-7xl mx-auto">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-xl font-bold text-gray-900">
            {schema.titulo} — nº {sub.numero}
          </h2>
          <p className="text-sm text-gray-500">
            Instrumento {sub.tipo_instrumento} ·{" "}
            <span
              className={
                sub.status === "submitted"
                  ? "text-green-700"
                  : "text-yellow-700"
              }
            >
              {sub.status}
            </span>
          </p>
        </div>
        <div className="flex gap-2">
          {hasPdf ? (
            <button
              className="btn-secondary"
              onClick={() => setShowPdf(!showPdf)}
            >
              {showPdf ? "Esconder PDF" : "Mostrar PDF"}
            </button>
          ) : null}
          <button className="btn-secondary" onClick={() => nav(-1)}>← Voltar</button>
        </div>
      </div>

      {errCount > 0 ? (
        <div className="mb-4 p-3 bg-red-50 border border-red-300 rounded text-sm text-red-700">
          {errCount} campo(s) obrigatório(s) não preenchido(s).
        </div>
      ) : null}

      <div className={hasPdf && showPdf ? "flex gap-4" : ""}>
        {hasPdf && showPdf ? (
          <div className="w-1/2 sticky top-4 self-start max-h-[90vh]">
            <PdfViewer url={`/api/scans/items/${sub.id}/pdf`} />
          </div>
        ) : null}

        <div className={hasPdf && showPdf ? "w-1/2 overflow-y-auto" : "w-full"}>
          <FormRenderer
            schema={schema}
            values={values}
            onChange={handleChange}
            suggestions={suggestions}
          />

          <div className="flex justify-end gap-3 mt-6 py-4 border-t border-gray-200 sticky bottom-0 bg-gray-50">
            <button
              className="btn-secondary"
              onClick={() => handleSave("draft")}
              disabled={update.isPending}
            >
              Salvar rascunho
            </button>
            <button
              className="btn-primary"
              onClick={() => handleSave("submitted")}
              disabled={update.isPending}
            >
              {update.isPending ? "Salvando…" : "Confirmar envio"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
