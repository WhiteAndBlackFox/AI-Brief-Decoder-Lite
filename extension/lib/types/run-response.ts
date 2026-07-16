import type { BriefDecodeResult } from '@/lib/types/brief-decode-result';
import type { ErrorCode } from '@/lib/types/error-code';
import type { RunStatus } from '@/lib/types/run-status';

export interface RunResponse {
  id: string;
  status: RunStatus;
  structured_result: BriefDecodeResult | null;
  error_code: ErrorCode | null;
  error_message: string | null;
  created_at: string;
  updated_at: string;
}
