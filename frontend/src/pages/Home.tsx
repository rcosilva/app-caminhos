import { Link } from "react-router-dom";
import { useFormList, usePreviewNumero, useSubmissions } from "../api/hooks";

const TIPO_LABEL: Record<string, string> = {
  "01": "Ficha Cadastral dos Adultos",
  "02": "Ficha Cadastral das Crianças",
  "03": "Questionário Amostral dos Adultos",
  "04": "Questionário Amostral dos Adolescentes",
};

export function Home() {
  const { data: forms = [] } = useFormList();
  const { data: previaN } = usePreviewNumero();
  const { data: submissions = [] } = useSubmissions();

  const countByTipo = submissions.reduce<Record<string, number>>((acc, s) => {
    acc[s.tipo_instrumento] = (acc[s.tipo_instrumento] ?? 0) + 1;
    return acc;
  }, {});

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Início</h2>
          {previaN ? (
            <p className="text-sm text-gray-500">
              Próximo número: <strong>{previaN.proximo_numero}</strong>
            </p>
          ) : null}
        </div>
      </div>

      <section className="mb-8">
        <h3 className="text-lg font-semibold text-gray-700 mb-3">Novo formulário</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {(forms.length ? forms : Object.entries(TIPO_LABEL).map(([tipo, titulo]) => ({ tipo, titulo, codigo_instrumento: Number(tipo) }))).map(
            (f) => (
              <Link
                key={f.tipo}
                to={`/novo/${f.tipo}`}
                className="block p-4 rounded-lg border border-gray-200 bg-white hover:border-brand-500 hover:shadow transition"
              >
                <div className="text-xs text-gray-400 mb-1">Instrumento {f.tipo}</div>
                <div className="font-medium text-gray-800">{f.titulo}</div>
                <div className="text-xs text-gray-500 mt-2">
                  {countByTipo[f.tipo] ?? 0} registros
                </div>
              </Link>
            ),
          )}
        </div>
      </section>

      <section>
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-lg font-semibold text-gray-700">Últimos registros</h3>
        </div>
        <div className="bg-white border border-gray-200 rounded-lg overflow-hidden">
          <table className="min-w-full text-sm">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-4 py-2 text-left font-medium text-gray-600">Nº</th>
                <th className="px-4 py-2 text-left font-medium text-gray-600">Tipo</th>
                <th className="px-4 py-2 text-left font-medium text-gray-600">Nome/Status</th>
                <th className="px-4 py-2 text-left font-medium text-gray-600">Data</th>
                <th className="px-4 py-2 text-left font-medium text-gray-600">Entrevistador</th>
                <th className="px-4 py-2 text-left font-medium text-gray-600"></th>
              </tr>
            </thead>
            <tbody>
              {submissions.slice(0, 20).map((s) => (
                <tr key={s.id} className="border-t border-gray-100 hover:bg-gray-50">
                  <td className="px-4 py-2 font-mono">{s.numero}</td>
                  <td className="px-4 py-2">
                    <span className="text-xs bg-gray-100 rounded px-1">{s.tipo_instrumento}</span>
                  </td>
                  <td className="px-4 py-2">
                    {(s.payload as Record<string, unknown>)?.nome as string ?? "—"}
                    <span
                      className={
                        "ml-2 text-xs rounded px-1 " +
                        (s.status === "submitted"
                          ? "bg-green-100 text-green-700"
                          : "bg-yellow-100 text-yellow-700")
                      }
                    >
                      {s.status}
                    </span>
                  </td>
                  <td className="px-4 py-2">{s.data_entrevista ?? "—"}</td>
                  <td className="px-4 py-2">{s.entrevistador ?? "—"}</td>
                  <td className="px-4 py-2">
                    <Link to={`/submissions/${s.id}`} className="text-brand-600 hover:underline">
                      Editar
                    </Link>
                  </td>
                </tr>
              ))}
              {submissions.length === 0 ? (
                <tr>
                  <td colSpan={6} className="px-4 py-8 text-center text-gray-500">
                    Nenhum registro ainda. Clique em um instrumento acima para começar.
                  </td>
                </tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
