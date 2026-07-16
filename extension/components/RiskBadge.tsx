import type { Severity } from '@/lib/types';

export function RiskBadge({ severity }: { severity: Severity }) {
  return <span className={`risk-badge risk-badge--${severity}`}>{severity}</span>;
}
