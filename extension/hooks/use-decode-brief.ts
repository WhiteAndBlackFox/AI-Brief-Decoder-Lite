import { useState } from 'react';
import { ApiError, decodeBrief } from '@/lib/api';
import type { BriefDecodeResult } from '@/lib/types';

export type DecodeState =
  | { kind: 'idle' }
  | { kind: 'loading' }
  | { kind: 'result'; result: BriefDecodeResult }
  | { kind: 'error'; message: string; code?: string | null };

export function useDecodeBrief() {
  const [state, setState] = useState<DecodeState>({ kind: 'idle' });

  async function submit(text: string) {
    setState({ kind: 'loading' });

    try {
      const run = await decodeBrief(text);

      if (run.status === 'succeeded' && run.structured_result) {
        setState({ kind: 'result', result: run.structured_result });
      } else {
        setState({
          kind: 'error',
          message: run.error_message ?? 'The brief could not be decoded.',
          code: run.error_code,
        });
      }
    } catch (error) {
      if (!(error instanceof ApiError)) {
        console.error('Unexpected error while decoding brief', error);
      }
      const message = error instanceof ApiError ? error.message : 'Unexpected error.';
      setState({ kind: 'error', message });
    }
  }

  return { state, submit };
}
