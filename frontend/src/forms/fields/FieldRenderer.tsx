import type { Question } from "../../api/types";
import { ScalarField } from "./ScalarField";
import { SingleChoice } from "./SingleChoice";
import { MultiChoice } from "./MultiChoice";
import { GridSimNao } from "./GridSimNao";
import { GridGeneric } from "./GridGeneric";
import { GridRank12 } from "./GridRank12";
import { LikertPair } from "./LikertPair";
import { TempoComposto } from "./TempoComposto";
import { RendaComposta } from "./RendaComposta";

export interface FieldProps {
  question: Question;
  value: unknown;
  onChange: (v: unknown) => void;
  readOnly?: boolean;
}

export function FieldRenderer(props: FieldProps) {
  const { question } = props;
  const labelNode = (
    <div className="mb-1">
      <label className="font-medium text-gray-800">{question.texto}</label>
      {question.obrigatoria ? <span className="text-red-500 ml-1">*</span> : null}
      {question.instrucao_entrevistador ? (
        <div className="text-xs italic text-gray-500 uppercase">
          {question.instrucao_entrevistador}
        </div>
      ) : null}
    </div>
  );

  const body = renderBody(props);

  return (
    <div>
      {labelNode}
      {body}
    </div>
  );
}

function renderBody(props: FieldProps) {
  const { question, value, onChange, readOnly } = props;
  switch (question.tipo) {
    case "text":
    case "textarea":
    case "digits":
    case "date":
    case "number_currency":
      return <ScalarField question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "single":
      return <SingleChoice question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "multi":
    case "multi_max":
      return <MultiChoice question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "grid_sim_nao":
    case "grid_sim_nao_naosei":
    case "grid_tem_tratamento":
    case "grid_faz_gostaria":
    case "grid_conhece_participa":
      return <GridSimNao question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "grid_freq":
    case "grid_violencia":
    case "grid_rating_0_5":
      return <GridGeneric question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "grid_rank_1_2":
      return <GridRank12 question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "likert_pair":
      return <LikertPair question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "tempo_composto":
      return <TempoComposto question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    case "renda_composta":
      return <RendaComposta question={question} value={value} onChange={onChange} readOnly={readOnly} />;
    default:
      return <div className="text-red-600 text-sm">Tipo não suportado: {question.tipo}</div>;
  }
}
