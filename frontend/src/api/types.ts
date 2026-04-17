// Tipos espelhando schema_types.py do backend.
export type QuestionTipo =
  | "text"
  | "textarea"
  | "digits"
  | "date"
  | "single"
  | "multi"
  | "multi_max"
  | "number_currency"
  | "grid_sim_nao"
  | "grid_sim_nao_naosei"
  | "grid_rank_1_2"
  | "grid_freq"
  | "grid_rating_0_5"
  | "grid_tem_tratamento"
  | "grid_faz_gostaria"
  | "grid_violencia"
  | "grid_conhece_participa"
  | "likert_pair"
  | "tempo_composto"
  | "renda_composta";

export interface Option {
  valor: number;
  label: string;
  outro_texto: boolean;
  is_sublinhado: boolean;
}

export interface GridRow {
  id: string;
  label: string;
  outro_texto?: boolean;
}

export interface GridColumn {
  valor: number;
  label: string;
}

export interface Subcampo {
  id: string;
  label: string;
  tipo: string;
}

export interface Question {
  id: string;
  texto: string;
  tipo: QuestionTipo;
  obrigatoria: boolean;
  instrucao_entrevistador: string | null;
  opcoes: Option[];
  linhas: GridRow[];
  colunas: GridColumn[];
  max_selecoes: number | null;
  nao_se_aplica: boolean;
  skip_to: Record<string, string> | null;
  condicional: string | null;
  subcampos: Subcampo[];
}

export interface Section {
  id: string;
  titulo: string;
  descricao: string | null;
  questoes: Question[];
}

export interface FormSchema {
  tipo: string;
  codigo_instrumento: number;
  titulo: string;
  secoes: Section[];
}

export interface SubmissionOut {
  id: number;
  numero: number;
  tipo_instrumento: string;
  status: "draft" | "submitted";
  data_entrevista: string | null;
  entrevistador: string | null;
  supervisor: string | null;
  facilitador: string | null;
  payload: Record<string, unknown>;
  scan_pdf_path: string | null;
  created_by: number | null;
  created_at: string;
  updated_at: string;
}

export interface ScanJobOut {
  id: number;
  tipo_instrumento: string;
  total_files: number;
  processed: number;
  created_at: string;
}

export interface ScanItemOut {
  id: number;
  job_id: number;
  filename: string;
  status:
    | "queued"
    | "processing"
    | "ready_for_review"
    | "submitted"
    | "error";
  submission_id: number | null;
  error_message: string | null;
  vision_prefill: Record<string, unknown> | null;
}
