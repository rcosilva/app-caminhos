import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { useDashboardStats } from "../api/hooks";

const COLORS = ["#3c6ea0", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#ec4899"];

export function Dashboard() {
  const { data: stats, isLoading } = useDashboardStats();

  if (isLoading) return <div className="p-4 text-gray-500">Carregando estatísticas…</div>;
  if (!stats) return null;

  const s = stats as Record<string, unknown>;

  const totalGeral = (s.total_geral as number) ?? 0;
  const byTipo = (s.por_instrumento as { tipo: string; total: number }[]) ?? [];
  const byDia = (s.por_dia as { data: string; total: number }[]) ?? [];
  const byGenero = (s.por_genero as { label: string; total: number }[]) ?? [];
  const byCorRaca = (s.por_cor_raca as { label: string; total: number }[]) ?? [];
  const bairros = (s.por_bairro as { bairro: string; total: number }[]) ?? [];

  return (
    <div>
      <h2 className="text-xl font-bold text-gray-900 mb-6">Dashboard</h2>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        <MetricCard label="Total registros" value={totalGeral} />
        {byTipo.map((b) => (
          <MetricCard key={b.tipo} label={`Instrumento ${b.tipo}`} value={b.total} />
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
        <Card title="Entrevistas por dia (últimos 30 dias)">
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={byDia}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="data" tick={{ fontSize: 11 }} />
              <YAxis allowDecimals={false} />
              <Tooltip />
              <Line type="monotone" dataKey="total" stroke="#3c6ea0" dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </Card>

        <Card title="Total por instrumento">
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={byTipo}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="tipo" />
              <YAxis allowDecimals={false} />
              <Tooltip />
              <Bar dataKey="total" fill="#3c6ea0" />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
        <Card title="Distribuição por Gênero">
          <PizzaChart data={byGenero} />
        </Card>
        <Card title="Distribuição por Cor/Raça">
          <PizzaChart data={byCorRaca} />
        </Card>
      </div>

      {bairros.length > 0 ? (
        <Card title="Cobertura por Bairro">
          <div className="overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-3 py-2 text-left font-medium">Bairro</th>
                  <th className="px-3 py-2 text-right font-medium">Total</th>
                </tr>
              </thead>
              <tbody>
                {bairros.map((b) => (
                  <tr key={b.bairro} className="border-t border-gray-100">
                    <td className="px-3 py-1">{b.bairro || "—"}</td>
                    <td className="px-3 py-1 text-right">{b.total}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </Card>
      ) : null}
    </div>
  );
}

function MetricCard({ label, value }: { label: string; value: number }) {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-4 text-center">
      <div className="text-3xl font-bold text-brand-600">{value}</div>
      <div className="text-sm text-gray-500 mt-1">{label}</div>
    </div>
  );
}

function Card({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-4">
      <h3 className="font-semibold text-gray-700 mb-3">{title}</h3>
      {children}
    </div>
  );
}

function PizzaChart({ data }: { data: { label: string; total: number }[] }) {
  return (
    <ResponsiveContainer width="100%" height={220}>
      <PieChart>
        <Pie
          data={data}
          dataKey="total"
          nameKey="label"
          cx="50%"
          cy="50%"
          outerRadius={80}
          label={({ name, percent }) =>
            `${String(name ?? "")} ${((percent ?? 0) * 100).toFixed(0)}%`
          }
          labelLine={false}
        >
          {data.map((_, i) => (
            <Cell key={i} fill={COLORS[i % COLORS.length]} />
          ))}
        </Pie>
        <Tooltip />
        <Legend />
      </PieChart>
    </ResponsiveContainer>
  );
}
