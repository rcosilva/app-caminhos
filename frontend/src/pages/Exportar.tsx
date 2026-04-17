import { getToken } from "../api/client";

const INSTRUMENTOS = [
  { tipo: "01", titulo: "Ficha Cadastral dos Adultos" },
  { tipo: "02", titulo: "Ficha Cadastral das Crianças" },
  { tipo: "03", titulo: "Questionário Amostral dos Adultos" },
  { tipo: "04", titulo: "Questionário Amostral dos Adolescentes" },
];

export function Exportar() {
  function download(tipo: string) {
    const tok = getToken();
    const url = `/api/export/${tipo}.csv${tok ? `?token=${tok}` : ""}`;
    const a = document.createElement("a");
    a.href = url;
    a.download = `instrumento_${tipo}.csv`;
    a.click();
  }

  return (
    <div className="max-w-xl mx-auto">
      <h2 className="text-xl font-bold text-gray-900 mb-6">Exportar CSV</h2>
      <p className="text-sm text-gray-500 mb-4">
        Cada arquivo contém todas as submissões do instrumento com uma coluna por campo.
        O arquivo está em UTF-8 com BOM (compatível com Excel).
      </p>
      <div className="space-y-3">
        {INSTRUMENTOS.map((inst) => (
          <div
            key={inst.tipo}
            className="flex items-center justify-between bg-white border border-gray-200 rounded-lg p-4"
          >
            <div>
              <div className="text-xs text-gray-400">Instrumento {inst.tipo}</div>
              <div className="font-medium text-gray-800">{inst.titulo}</div>
            </div>
            <button
              className="btn-primary"
              onClick={() => download(inst.tipo)}
            >
              Baixar CSV
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
