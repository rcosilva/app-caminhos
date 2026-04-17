import { useState } from "react";
import { getToken } from "../api/client";

interface PdfViewerProps {
  url: string;
}

export function PdfViewer({ url }: PdfViewerProps) {
  const [page, setPage] = useState(1);
  // Inclui token como query param para que o <object> tenha acesso
  const tok = getToken();
  const src = tok ? `${url}?token=${tok}` : url;

  return (
    <div className="flex flex-col h-full border border-gray-300 rounded bg-white">
      <div className="flex items-center gap-2 p-2 border-b border-gray-200 text-sm">
        <button
          className="btn-secondary py-0.5 px-2"
          onClick={() => setPage((p) => Math.max(1, p - 1))}
        >
          ‹
        </button>
        <span>Pág. {page}</span>
        <button
          className="btn-secondary py-0.5 px-2"
          onClick={() => setPage((p) => p + 1)}
        >
          ›
        </button>
        <a
          href={src}
          target="_blank"
          rel="noreferrer"
          className="ml-auto text-brand-600 hover:underline text-xs"
        >
          Abrir em nova aba
        </a>
      </div>
      <div className="flex-1 overflow-hidden">
        <iframe
          src={src + `#page=${page}`}
          className="w-full h-full min-h-[600px]"
          title="PDF"
        />
      </div>
    </div>
  );
}
