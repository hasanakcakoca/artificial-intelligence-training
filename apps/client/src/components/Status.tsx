export function Status({ loading, error }: { loading: boolean; error: string }) {
  if (loading) return <p role="status">Model çalışıyor…</p>;
  if (error) return <p role="alert" className="error">{error}</p>;
  return null;
}
