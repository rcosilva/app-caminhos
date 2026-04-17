import type { FieldProps } from "./FieldRenderer";

export function ScalarField({ question, value, onChange, readOnly }: FieldProps) {
  const common = {
    disabled: readOnly,
    value: (value as string | number | undefined) ?? "",
    onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) =>
      onChange(e.target.value),
    className: "w-full",
  };
  switch (question.tipo) {
    case "textarea":
      return <textarea rows={3} {...common} />;
    case "digits":
      return <input type="number" inputMode="numeric" step="1" min={0} {...common} />;
    case "number_currency":
      return (
        <div className="flex items-center gap-1">
          <span className="text-gray-500 text-sm">R$</span>
          <input type="number" step="0.01" min={0} {...common} />
        </div>
      );
    case "date":
      return <input type="date" {...common} />;
    default:
      return <input type="text" {...common} />;
  }
}
