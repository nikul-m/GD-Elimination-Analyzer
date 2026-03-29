export type HeatmapBin = {
  bin: string;
  start_x: number;
  end_x: number;
  count: number;
};

const API_BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:5000";

export async function fetchHeatmap(params: {
  mode?: string;
  minAttempt?: number;
  maxAttempt?: number;
  levelId?: number;
}) {
  const search = new URLSearchParams();
  if (params.mode && params.mode !== "all") search.set("mode", params.mode);
  if (params.minAttempt !== undefined)
    search.set("min_attempt", String(params.minAttempt));
  if (params.maxAttempt !== undefined)
    search.set("max_attempt", String(params.maxAttempt));
  if (params.levelId !== undefined) search.set("level_id", String(params.levelId));

  const res = await fetch(`${API_BASE}/api/runs/heatmap?${search.toString()}`, {
    cache: "no-store"
  });

  if (!res.ok) {
    throw new Error(`Heatmap request failed: ${res.status}`);
  }

  return (await res.json()) as { items: HeatmapBin[]; bin_size: number };
}
