import { useState } from "react";
import { Status } from "../../components/Status";
import { api } from "../../lib/api";
import { useRequest } from "../../lib/useRequest";

export function VisionPage() {
  const [file, setFile] = useState<File>();
  const { data, error, loading, run } = useRequest<Record<string, unknown>>();

  return (
    <section>
      <h2>Görüntü tanıma</h2>
      <input type="file" accept="image/*" aria-label="Resim" onChange={(e) => setFile(e.target.files?.[0])} />
      <button disabled={!file || loading} onClick={() => file && run(() => api.upload("/vision/classify", file))}>
        Giysi türünü bul
      </button>
      <button disabled={!file || loading} onClick={() => file && run(() => api.upload("/vision/invoice", file))}>
        Faturayı oku
      </button>
      <Status loading={loading} error={error} />
      {data && <pre>{JSON.stringify(data, null, 2)}</pre>}
    </section>
  );
}
