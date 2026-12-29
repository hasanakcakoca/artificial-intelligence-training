import { useState } from "react";
import { Status } from "../../components/Status";
import { api } from "../../lib/api";
import { useRequest } from "../../lib/useRequest";

interface Result {
  answer: string;
  sources: { source: string; title: string; score: number }[];
}

export function RagPage() {
  const [question, setQuestion] = useState("Overfitting nedir?");
  const { data, error, loading, run } = useRequest<Result>();

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        run(() => api.post("/rag/ask", { question }));
      }}
    >
      <h2>Dokümanlarla sohbet</h2>
      <input aria-label="Soru" value={question} onChange={(e) => setQuestion(e.target.value)} />
      <button disabled={loading || !question.trim()}>Sor</button>
      <Status loading={loading} error={error} />
      {data && (
        <>
          <p className="answer">{data.answer}</p>
          <ol>
            {data.sources.map((s, i) => (
              <li key={i}>
                {s.source} › {s.title} ({s.score.toFixed(2)})
              </li>
            ))}
          </ol>
        </>
      )}
    </form>
  );
}
