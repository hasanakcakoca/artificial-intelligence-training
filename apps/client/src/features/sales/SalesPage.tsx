import { useState } from "react";
import { Status } from "../../components/Status";
import { api } from "../../lib/api";
import { useRequest } from "../../lib/useRequest";

interface Result {
  forecast: { date: string; sales: number; campaign: number }[];
}
interface Anomalies {
  anomalies: { date: string; sales: number; expected: number }[];
}

export function SalesPage() {
  const [days, setDays] = useState(14);
  const forecast = useRequest<Result>();
  const anomalies = useRequest<Anomalies>();
  const max = Math.max(1, ...(forecast.data?.forecast.map((r) => r.sales) ?? []));

  return (
    <section>
      <h2>Satış tahmini</h2>
      <label>
        Gün sayısı{" "}
        <input type="number" min={1} max={90} value={days} onChange={(e) => setDays(Number(e.target.value))} />
      </label>
      <button disabled={forecast.loading} onClick={() => forecast.run(() => api.post("/sales/forecast", { days }))}>
        Tahmin et
      </button>
      <button disabled={anomalies.loading} onClick={() => anomalies.run(() => api.get("/sales/anomalies"))}>
        Anormal günleri bul
      </button>
      <Status loading={forecast.loading} error={forecast.error} />
      <Status loading={anomalies.loading} error={anomalies.error} />
      {forecast.data && (
        <table>
          <tbody>
            {forecast.data.forecast.map((row) => (
              <tr key={row.date}>
                <td>{row.date}</td>
                <td className="number">{row.sales}</td>
                <td className="bar">
                  <span style={{ width: `${(row.sales / max) * 100}%` }} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      {anomalies.data && (
        <ul>
          {anomalies.data.anomalies.map((a) => (
            <li key={a.date}>
              {a.date}: satış {a.sales}, beklenen {a.expected}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
