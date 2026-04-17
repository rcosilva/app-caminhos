import type { Question } from "../api/types";

/** Avalia a expressão condicional de uma questão contra o `values`.
 *  Suporta: `qid == N`, `qid != N`, `qid > N`, `qid < N`, `qid >= N`, `qid <= N`.
 *  Se a expressão não casar, a questão é mostrada (fail-open).
 */
export function shouldShowQuestion(
  q: Question,
  values: Record<string, unknown>,
): boolean {
  if (!q.condicional) return true;
  const m = q.condicional.match(
    /^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(==|!=|>=|<=|>|<)\s*(-?\d+(?:\.\d+)?)\s*$/,
  );
  if (!m) return true;
  const [, qid, op, numStr] = m;
  const rawVal = values[qid];
  if (rawVal === undefined || rawVal === null || rawVal === "") return false;
  const num = Number(numStr);
  const left = typeof rawVal === "number" ? rawVal : Number(rawVal);
  if (Number.isNaN(left)) return false;
  switch (op) {
    case "==": return left === num;
    case "!=": return left !== num;
    case ">":  return left > num;
    case "<":  return left < num;
    case ">=": return left >= num;
    case "<=": return left <= num;
  }
  return true;
}

/** Valida obrigatoriedade simples no cliente (o servidor faz a validação autoritária). */
export function validateRequired(
  schema: { secoes: { questoes: Question[] }[] },
  values: Record<string, unknown>,
): Record<string, string> {
  const errors: Record<string, string> = {};
  for (const sec of schema.secoes) {
    for (const q of sec.questoes) {
      if (!q.obrigatoria) continue;
      if (!shouldShowQuestion(q, values)) continue;
      const v = values[q.id];
      if (v === undefined || v === null || v === "" || (Array.isArray(v) && v.length === 0)) {
        errors[q.id] = "Campo obrigatório";
      }
    }
  }
  return errors;
}
