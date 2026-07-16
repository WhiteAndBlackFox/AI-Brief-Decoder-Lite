import { fetchJson } from '@/lib/api/fetch-json';
import type { DecodeRequest, RunResponse } from '@/lib/types';

export function decodeBrief(text: string): Promise<RunResponse> {
  const payload: DecodeRequest = { text };
  return fetchJson<RunResponse>('/v1/briefs/decode', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}
