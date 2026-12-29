import { useState } from "react";

/** Bir isteğin yükleniyor / sonuç / hata durumunu tutar. */
export function useRequest<T>() {
  const [data, setData] = useState<T>();
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function run(task: () => Promise<T>) {
    setLoading(true);
    setError("");
    setData(undefined);
    try {
      setData(await task());
    } catch (e) {
      setError(e instanceof Error ? e.message : "Bilinmeyen hata");
    } finally {
      setLoading(false);
    }
  }

  return { data, error, loading, run };
}
