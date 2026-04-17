import { useRef, useState } from "react";
import { Link } from "react-router-dom";
import { useCreateScanJob, useFormList, useScanJobs } from "../api/hooks";

export function Lote() {
  const { data: jobs = [], isLoading } = useScanJobs();
  const { data: forms = [] } = useFormList();
  const createJob = useCreateScanJob();
  const fileRef = useRef<HTMLInputElement>(null);
  const [tipo, setTipo] = useState("");
  const [files, setFiles] = useState<File[]>([]);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!tipo || files.length === 0) return;
    await createJob.mutateAsync({ tipo_instrumento: tipo, files });
    setFiles([]);
    setTipo("");
    if (fileRef.current) fileRef.current.value = "";
  }

  return (
    <div className="max-w-3xl mx-auto">
      <h2 className="text-xl font-bold text-gray-900 mb-6">Upload em Lote</h2>

      <section className="bg-white border border-gray-200 rounded-lg p-5 mb-6">
        <h3 className="font-semibold text-gray-700 mb-3">Enviar PDFs digitalizados</h3>
        <form onSubmit={submit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Instrumento
            </label>
            <select
              value={tipo}
              onChange={(e) => setTipo(e.target.value)}
              className="w-full"
              required
            >
              <option value="">Selecione…</option>
              {(forms.length
                ? forms
                : [
                    { tipo: "01", titulo: "Ficha Cadastral dos Adultos" },
                    { tipo: "02", titulo: "Ficha Cadastral das Crianças" },
                    { tipo: "03", titulo: "Questionário Amostral dos Adultos" },
                    { tipo: "04", titulo: "Questionário Amostral dos Adolescentes" },
                  ]
              ).map((f) => (
                <option key={f.tipo} value={f.tipo}>
                  {f.tipo} — {f.titulo}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Arquivos PDF
            </label>
            <input
              ref={fileRef}
              type="file"
              accept=".pdf"
              multiple
              required
              onChange={(e) => setFiles(Array.from(e.target.files ?? []))}
              className="w-full"
            />
            {files.length > 0 ? (
              <p className="text-xs text-gray-500 mt-1">{files.length} arquivo(s) selecionado(s)</p>
            ) : null}
          </div>
          <button
            type="submit"
            className="btn-primary"
            disabled={createJob.isPending || !tipo || files.length === 0}
          >
            {createJob.isPending ? "Enviando…" : "Iniciar processamento"}
          </button>
          {createJob.isError ? (
            <p className="text-sm text-red-600">Erro ao criar lote. Verifique a API key Anthropic em Configurações.</p>
          ) : null}
        </form>
      </section>

      <section>
        <h3 className="font-semibold text-gray-700 mb-3">Lotes enviados</h3>
        {isLoading ? (
          <p className="text-gray-500">Carregando…</p>
        ) : jobs.length === 0 ? (
          <p className="text-gray-500">Nenhum lote ainda.</p>
        ) : (
          <div className="space-y-2">
            {jobs.map((job) => {
              const pct = job.total_files > 0
                ? Math.round((job.processed / job.total_files) * 100)
                : 0;
              return (
                <Link
                  key={job.id}
                  to={`/lote/${job.id}`}
                  className="block bg-white border border-gray-200 rounded-lg p-4 hover:border-brand-500 transition"
                >
                  <div className="flex justify-between items-center">
                    <div>
                      <span className="text-xs bg-gray-100 rounded px-1 mr-2">
                        {job.tipo_instrumento}
                      </span>
                      <span className="text-sm font-medium">
                        Lote #{job.id} — {job.total_files} arquivo(s)
                      </span>
                    </div>
                    <div className="text-sm text-gray-500">
                      {job.processed}/{job.total_files}
                    </div>
                  </div>
                  <div className="mt-2 h-2 bg-gray-100 rounded-full overflow-hidden">
                    <div
                      className="h-full bg-brand-500 transition-all"
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                </Link>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
}
