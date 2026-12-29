import { useState } from "react";
import { Status } from "../../components/Status";
import { api } from "../../lib/api";
import { useRequest } from "../../lib/useRequest";

interface Result {
  label: string;
  scores: Record<string, number>;
}

export function TextPage() {
  const [text, setText] = useState("paketim hâlâ gelmedi");
  const [method, setMethod] = useState("embedding");
  const { data, error, loading, run } = useRequest<Result>();

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        run(() => api.post("/text/classify", { text, method }));
      }}
    >
      <h2>Destek talebi sınıflandırma</h2>
      <textarea aria-label="Talep metni" rows={3} value={text} onChange={(e) => setText(e.target.value)} />
      <select aria-label="Yöntem" value={method} onChange={(e) => setMethod(e.target.value)}>
        <option value="embedding">Embedding (anlam)</option>
        <option value="tfidf">TF-IDF (harf parçaları)</option>
      </select>
      <button disabled={loading || !text.trim()}>Sınıflandır</button>
      <Status loading={loading} error={error} />
      {data && (
        <ul>
          {Object.entries(data.scores)
            .sort(([, a], [, b]) => b - a)
            .map(([label, score]) => (
              <li key={label}>
                {label === data.label ? <strong>{label}</strong> : label}: %{Math.round(score * 100)}
              </li>
            ))}
        </ul>
      )}
    </form>
  );
}
