"use client";

import { useEffect, useState } from "react";
import HeatmapChart from "../components/HeatmapChart";
import { fetchHeatmap, HeatmapBin } from "../lib/api";

const MODES = ["all", "cube", "ship", "ball", "ufo", "wave", "robot", "spider"];

export default function HomePage() {
  const [mode, setMode] = useState("all");
  const [levelId, setLevelId] = useState(12345);
  const [minAttempt, setMinAttempt] = useState(1);
  const [maxAttempt, setMaxAttempt] = useState(200);
  const [data, setData] = useState<HeatmapBin[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        const res = await fetchHeatmap({ mode, minAttempt, maxAttempt, levelId });
        setData(res.items);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    };

    load();
  }, [mode, levelId, minAttempt, maxAttempt]);

  return (
    <main className="container">
      <h1>Geometry Dash Elimination Analyzer</h1>
      <p>Heatmap over level timeline, filterable by mode and attempt range.</p>

      <section className="controls">
        <label>
          Level ID
          <input
            type="number"
            value={levelId}
            onChange={(e) => setLevelId(Number(e.target.value))}
          />
        </label>

        <label>
          Game Mode
          <select value={mode} onChange={(e) => setMode(e.target.value)}>
            {MODES.map((m) => (
              <option key={m} value={m}>
                {m}
              </option>
            ))}
          </select>
        </label>

        <label>
          Min Attempt
          <input
            type="number"
            value={minAttempt}
            onChange={(e) => setMinAttempt(Number(e.target.value))}
          />
        </label>

        <label>
          Max Attempt
          <input
            type="number"
            value={maxAttempt}
            onChange={(e) => setMaxAttempt(Number(e.target.value))}
          />
        </label>
      </section>

      {loading && <p>Loading heatmap...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && !error && data.length > 0 && <HeatmapChart data={data} />}
      {!loading && !error && data.length === 0 && (
        <p>No elimination events for selected filters.</p>
      )}
    </main>
  );
}
