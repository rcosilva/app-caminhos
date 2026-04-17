import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { setToken } from "../api/client";
import { useMe } from "../api/hooks";

export function Layout() {
  const nav = useNavigate();
  const { data: me } = useMe();

  function logout() {
    setToken(null);
    nav("/login");
  }

  const linkCls = ({ isActive }: { isActive: boolean }) =>
    "px-3 py-2 rounded text-sm " +
    (isActive ? "bg-brand-600 text-white" : "text-gray-700 hover:bg-gray-100");

  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 py-3 flex items-center gap-4">
          <h1 className="text-xl font-bold text-brand-700">Caminhos</h1>
          <span className="text-xs text-gray-500 hidden md:inline">
            Censo POP de Rua — Porto Alegre 2026
          </span>
          <nav className="flex gap-1 flex-wrap ml-auto">
            <NavLink to="/" end className={linkCls}>Início</NavLink>
            <NavLink to="/lote" className={linkCls}>Lote</NavLink>
            <NavLink to="/dashboard" className={linkCls}>Dashboard</NavLink>
            <NavLink to="/exportar" className={linkCls}>Exportar</NavLink>
            <NavLink to="/configuracoes" className={linkCls}>Configurações</NavLink>
          </nav>
          <div className="flex items-center gap-2 text-sm">
            {me ? <span className="text-gray-600">{me.username}</span> : null}
            <button className="btn-secondary" onClick={logout}>Sair</button>
          </div>
        </div>
      </header>
      <main className="flex-1 max-w-7xl w-full mx-auto p-4">
        <Outlet />
      </main>
    </div>
  );
}
