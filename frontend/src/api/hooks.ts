import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { api, setToken } from "./client";
import type {
  FormSchema,
  ScanItemOut,
  ScanJobOut,
  SubmissionOut,
} from "./types";

/** Autenticação */
export function useLogin() {
  return useMutation({
    mutationFn: async (vars: { username: string; password: string }) => {
      const body = new URLSearchParams();
      body.set("username", vars.username);
      body.set("password", vars.password);
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: body.toString(),
      });
      if (!res.ok) throw new Error("Credenciais inválidas");
      const data = (await res.json()) as { access_token: string };
      setToken(data.access_token);
      return data;
    },
  });
}

export function useMe() {
  return useQuery({
    queryKey: ["me"],
    queryFn: () => api.get<{ id: number; username: string; role: string; full_name: string | null }>("/api/auth/me"),
    retry: false,
  });
}

/** Formulários */
export function useFormList() {
  return useQuery({
    queryKey: ["forms"],
    queryFn: () => api.get<{ tipo: string; titulo: string; codigo_instrumento: number }[]>("/api/forms"),
  });
}

export function useFormSchema(tipo: string | undefined) {
  return useQuery({
    queryKey: ["form-schema", tipo],
    enabled: !!tipo,
    queryFn: () => api.get<FormSchema>(`/api/forms/${tipo}/schema`),
  });
}

/** Submissions */
export function useSubmissions(filters: { tipo?: string; status?: string } = {}) {
  const params = new URLSearchParams();
  if (filters.tipo) params.set("tipo", filters.tipo);
  if (filters.status) params.set("status", filters.status);
  return useQuery({
    queryKey: ["submissions", filters],
    queryFn: () =>
      api.get<SubmissionOut[]>(`/api/submissions?${params.toString()}`),
  });
}

export function useSubmission(id: number | undefined) {
  return useQuery({
    queryKey: ["submission", id],
    enabled: !!id,
    queryFn: () => api.get<SubmissionOut>(`/api/submissions/${id}`),
  });
}

export function useCreateSubmission() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: {
      tipo_instrumento: string;
      payload: Record<string, unknown>;
      status?: string;
      scan_job_id?: number | null;
      scan_pdf_path?: string | null;
    }) => api.post<SubmissionOut>("/api/submissions", body),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["submissions"] });
      qc.invalidateQueries({ queryKey: ["preview-numero"] });
    },
  });
}

export function useUpdateSubmission(id: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: {
      tipo_instrumento: string;
      payload: Record<string, unknown>;
      status?: string;
    }) => api.put<SubmissionOut>(`/api/submissions/${id}`, body),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["submission", id] });
      qc.invalidateQueries({ queryKey: ["submissions"] });
    },
  });
}

export function usePreviewNumero() {
  return useQuery({
    queryKey: ["preview-numero"],
    queryFn: () => api.get<{ proximo_numero: number }>("/api/submissions/preview-numero"),
  });
}

/** Scans */
export function useScanJobs() {
  return useQuery({
    queryKey: ["scan-jobs"],
    queryFn: () => api.get<ScanJobOut[]>("/api/scans/jobs"),
  });
}

export function useScanJob(id: number | undefined) {
  return useQuery({
    queryKey: ["scan-job", id],
    enabled: !!id,
    refetchInterval: 3000,
    queryFn: () =>
      api.get<{ job: ScanJobOut; items: ScanItemOut[] }>(`/api/scans/jobs/${id}`),
  });
}

export function useScanItem(id: number | undefined) {
  return useQuery({
    queryKey: ["scan-item", id],
    enabled: !!id,
    queryFn: () => api.get<ScanItemOut>(`/api/scans/items/${id}`),
  });
}

export function useCreateScanJob() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async (vars: { tipo_instrumento: string; files: File[] }) => {
      const fd = new FormData();
      fd.set("tipo_instrumento", vars.tipo_instrumento);
      for (const f of vars.files) fd.append("files", f);
      return api.post<ScanJobOut>("/api/scans/jobs", fd);
    },
    onSuccess: () => qc.invalidateQueries({ queryKey: ["scan-jobs"] }),
  });
}

export function useReprocessScanItem() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => api.post<ScanItemOut>(`/api/scans/items/${id}/reprocess`),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["scan-jobs"] }),
  });
}

/** Dashboard */
export function useDashboardStats() {
  return useQuery({
    queryKey: ["dashboard-stats"],
    queryFn: () => api.get<Record<string, unknown>>("/api/dashboard/stats"),
  });
}

/** Settings */
export function useSettings() {
  return useQuery({
    queryKey: ["settings"],
    queryFn: () =>
      api.get<{
        anthropic_api_key: string | null;
        vision_model: string;
        render_dpi: number;
      }>("/api/settings"),
  });
}

export function useUpdateSettings() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: Partial<{
      anthropic_api_key: string;
      vision_model: string;
      render_dpi: number;
    }>) => api.put("/api/settings", body),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["settings"] }),
  });
}
