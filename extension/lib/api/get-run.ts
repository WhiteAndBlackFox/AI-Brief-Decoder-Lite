import { fetchJson } from '@/lib/api/fetch-json';
import type { RunResponse } from '@/lib/types';

export function getRun(runId: string): Promise<RunResponse> {
  return fetchJson<RunResponse>(`/v1/briefs/runs/${runId}`);
}
