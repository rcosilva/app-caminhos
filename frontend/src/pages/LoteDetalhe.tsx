import { useNavigate, useParams } from "react-router-dom";
import { useScanJob, useReprocessScanItem } from "../api/hooks";
import type { ScanItemOut } from "../api/types";

const STATUS_LABEL: Record<string, string> = {
  queued: "Na fila",
  processing: "Processando…",
  ready_for_review: "Pronto para revisão",
  submitted: "Enviado",
  error: "Erro",
};

const STATUS_COLOR: Record<string, string> = {
  queued: "bg-gray-100 text-gray-700",
  processing: "bg-blue-100 text-blue-700",
  ready_for_review: "bg-yellow-100 text-yellow-700",
  submitted: "bg-green-100 text-green-700",
  error: "bg-red-100 text-red-700",
};

export function LoteDetalhe() {
  const { jobId } = useParams<{ jobId: string }>();
  const nav = useNavigate();
  const { data, isLoading } = useScanJob(Number(jobId));
  const reprocess = useReprocessScanItem();

  if (isLoading) return <div className="p-4 text-gray-500">Carregando…</div>;
  if (!data) return <div className="p-4 text-red-600">Lote não encontrado.</div>;

  const { job, items } = data;

  return (
    <div className="max-w-3xl mx-auto">
      <div className="flex items-center gap-3 mb-6">
        <button className="btn-secondary" onClick={() => nav(-1)}>← Voltar</button>
        <div>
          <h2 className="text-xl font-bold text-gray-900">Lote #{job.id}</h2>
          <p className="text-sm text-gray-500">
            Instrumento {job.tipo_instrumento} · {job.processed}/{job.total_files} processados
          </p>
        </div>
      </div>

      <div className="space-y-2">
        {items.map((item) => (
          <ScanItemRow
            key={item.id}
            item={item}
            tipoInstrumento={job.tipo_instrumento}
            onReprocess={() => reprocess.mutate(item.id)}
            onReview={() => {
              // Abre EditarFormulario com pré-preenchimento do Vision
              nav(`/novo/${job.tipo_instrumento}?scan_item=${item.id}`);
            }}
          />
        ))}
        {items.length === 0 ? (
          <p className="text-gray-500">Nenhum item neste lote.</p>
        ) : null}
      </div>
    </div>
  );
}

function ScanItemRow({
  item,
  onReprocess,
  onReview,
}: {
  item: ScanItemOut;
  tipoInstrumento: string;
  onReprocess: () => void;
  onReview: () => void;
}) {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-4">
      <div className="flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <div className="font-medium text-gray-800 truncate">{item.filename}</div>
          <div className="flex items-center gap-2 mt-1">
            <span
              className={
                "text-xs rounded px-1.5 py-0.5 " + (STATUS_COLOR[item.status] ?? "bg-gray-100")
              }
            >
              {STATUS_LABEL[item.status] ?? item.status}
            </span>
            {item.submission_id ? (
              <span className="text-xs text-gray-500">→ Sub #{item.submission_id}</span>
            ) : null}
          </div>
          {item.error_message ? (
            <p className="text-xs text-red-600 mt-1 truncate">{item.error_message}</p>
          ) : null}
        </div>
        <div className="flex gap-2 ml-4">
          {item.status === "ready_for_review" ? (
            <button className="btn-primary text-xs py-1 px-2" onClick={onReview}>
              Revisar
            </button>
          ) : null}
          {item.status === "error" ? (
            <button className="btn-secondary text-xs py-1 px-2" onClick={onReprocess}>
              Reprocessar
            </button>
          ) : null}
        </div>
      </div>
    </div>
  );
}
