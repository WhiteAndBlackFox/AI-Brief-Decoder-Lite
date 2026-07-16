import { CopyButton } from '@/components/CopyButton';
import { RiskBadge } from '@/components/RiskBadge';
import type { BriefDecodeResult } from '@/lib/types';

export function ResultView({ result }: { result: BriefDecodeResult }) {
  return (
    <div className="result-view">
      <div className="result-view__header">
        <h2>Result</h2>
        <CopyButton getText={() => JSON.stringify(result, null, 2)} />
      </div>

      <section>
        <h3>Summary</h3>
        <p>{result.summary}</p>
      </section>

      <section>
        <h3>Goals</h3>
        <ul>
          {result.goals.map((goal, index) => (
            <li key={index}>{goal}</li>
          ))}
        </ul>
      </section>

      <section>
        <h3>Deliverables</h3>
        <ul>
          {result.deliverables.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      </section>

      <section>
        <h3>Constraints</h3>
        <ul>
          {result.constraints.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>
      </section>

      <section>
        <h3>Risks</h3>
        <ul className="result-view__risks">
          {result.risks.map((risk, index) => (
            <li key={index}>
              <RiskBadge severity={risk.severity} />
              <strong>{risk.risk}</strong>
              <p>{risk.reason}</p>
            </li>
          ))}
        </ul>
      </section>

      <section>
        <h3>Clarifying questions</h3>
        <ul>
          {result.clarifying_questions.map((question, index) => (
            <li key={index}>{question}</li>
          ))}
        </ul>
      </section>

      <section>
        <h3>Recommended next action</h3>
        <p className="result-view__next-action">{result.recommended_next_action}</p>
      </section>
    </div>
  );
}
