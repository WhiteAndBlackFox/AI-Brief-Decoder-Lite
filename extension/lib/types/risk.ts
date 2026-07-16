import type { Severity } from '@/lib/types/severity';

export interface Risk {
  risk: string;
  severity: Severity;
  reason: string;
}
