import { Navigate, Route, Routes } from "react-router-dom";
import { Layout } from "./components/Layout";
import { RequireAuth } from "./components/RequireAuth";
import { Login } from "./pages/Login";
import { Home } from "./pages/Home";
import { NovoFormulario } from "./pages/NovoFormulario";
import { EditarFormulario } from "./pages/EditarFormulario";
import { Lote } from "./pages/Lote";
import { Exportar } from "./pages/Exportar";
import { Dashboard } from "./pages/Dashboard";
import { Configuracoes } from "./pages/Configuracoes";
import { LoteDetalhe } from "./pages/LoteDetalhe";

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route element={<RequireAuth><Layout /></RequireAuth>}>
        <Route path="/" element={<Home />} />
        <Route path="/novo/:tipo" element={<NovoFormulario />} />
        <Route path="/submissions/:id" element={<EditarFormulario />} />
        <Route path="/lote" element={<Lote />} />
        <Route path="/lote/:jobId" element={<LoteDetalhe />} />
        <Route path="/exportar" element={<Exportar />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/configuracoes" element={<Configuracoes />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
