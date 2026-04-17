import { useEffect, useState } from "react";
import { useSettings, useUpdateSettings } from "../api/hooks";
import { api } from "../api/client";

const MODELOS = [
  "claude-opus-4-6",
  "claude-sonnet-4-6",
  "claude-haiku-4-5-20251001",
];

export function Configuracoes() {
  const { data: settings } = useSettings();
  const update = useUpdateSettings();

  const [apiKey, setApiKey] = useState("");
  const [model, setModel] = useState("claude-sonnet-4-6");
  const [dpi, setDpi] = useState(200);
  const [testing, setTesting] = useState(false);
  const [testResult, setTestResult] = useState<string | null>(null);

  useEffect(() => {
    if (settings) {
      setApiKey(settings.anthropic_api_key ?? "");
      setModel(settings.vision_model ?? "claude-sonnet-4-6");
      setDpi(settings.render_dpi ?? 200);
    }
  }, [settings]);

  async function save(e: React.FormEvent) {
    e.preventDefault();
    await update.mutateAsync({
      anthropic_api_key: apiKey,
      vision_model: model,
      render_dpi: dpi,
    });
  }

  async function testKey() {
    setTesting(true);
    setTestResult(null);
    try {
      const res = await api.post<{ ok: boolean; message: string }>(
        "/api/settings/anthropic/test",
      );
      setTestResult(res.ok ? "✓ Chave válida" : "✗ " + res.message);
    } catch {
      setTestResult("✗ Erro ao testar chave");
    } finally {
      setTesting(false);
    }
  }

  return (
    <div className="max-w-lg mx-auto">
      <h2 className="text-xl font-bold text-gray-900 mb-6">Configurações</h2>
      <form onSubmit={save} className="bg-white border border-gray-200 rounded-lg p-6 space-y-5">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Anthropic API Key
          </label>
          <div className="flex gap-2">
            <input
              type="password"
              value={apiKey}
              onChange={(e) => setApiKey(e.target.value)}
              placeholder="sk-ant-…"
              className="flex-1"
            />
            <button
              type="button"
              className="btn-secondary"
              onClick={testKey}
              disabled={testing || !apiKey}
            >
              {testing ? "Testando…" : "Testar"}
            </button>
          </div>
          {testResult ? (
            <p
              className={
                "text-sm mt-1 " +
                (testResult.startsWith("✓") ? "text-green-600" : "text-red-600")
              }
            >
              {testResult}
            </p>
          ) : null}
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Modelo Vision
          </label>
          <select
            value={model}
            onChange={(e) => setModel(e.target.value)}
            className="w-full"
          >
            {MODELOS.map((m) => (
              <option key={m} value={m}>{m}</option>
            ))}
          </select>
          <p className="text-xs text-gray-500 mt-1">
            claude-sonnet-4-6 oferece boa qualidade com custo menor. Opus tem maior precisão.
          </p>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            DPI de renderização do PDF ({dpi})
          </label>
          <input
            type="range"
            min={100}
            max={300}
            step={50}
            value={dpi}
            onChange={(e) => setDpi(Number(e.target.value))}
            className="w-full"
          />
          <div className="flex justify-between text-xs text-gray-400">
            <span>100 (rápido)</span><span>300 (alta qualidade)</span>
          </div>
        </div>

        <button
          type="submit"
          className="btn-primary w-full justify-center"
          disabled={update.isPending}
        >
          {update.isPending ? "Salvando…" : "Salvar configurações"}
        </button>
        {update.isSuccess ? (
          <p className="text-sm text-green-600 text-center">Salvo com sucesso.</p>
        ) : null}
      </form>
    </div>
  );
}
