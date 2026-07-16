import type { Risk } from '@/lib/types/risk';

export interface BriefDecodeResult {
  summary: string;
  goals: string[];
  deliverables: string[];
  constraints: string[];
  risks: Risk[];
  clarifying_questions: string[];
  recommended_next_action: string;
}
