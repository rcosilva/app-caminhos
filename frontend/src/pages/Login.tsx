import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useLogin } from "../api/hooks";

export function Login() {
  const nav = useNavigate();
  const login = useLogin();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    try {
      await login.mutateAsync({ username, password });
      nav("/");
    } catch {
      // error shown below
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-sm">
        <h1 className="text-2xl font-bold text-brand-700 mb-1">Caminhos</h1>
        <p className="text-sm text-gray-500 mb-6">Censo POP de Rua — Porto Alegre 2026</p>
        <form onSubmit={submit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Usuário</label>
            <input
              type="text"
              autoFocus
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              className="w-full"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Senha</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full"
              required
            />
          </div>
          {login.isError ? (
            <p className="text-sm text-red-600">Credenciais inválidas.</p>
          ) : null}
          <button
            type="submit"
            disabled={login.isPending}
            className="btn-primary w-full justify-center"
          >
            {login.isPending ? "Entrando…" : "Entrar"}
          </button>
        </form>
      </div>
    </div>
  );
}
