interface ErrorStateProps {
  message: string;
  code?: string | null;
  onRetry: () => void;
}

export function ErrorState({ message, code, onRetry }: ErrorStateProps) {
  return (
    <div className="error-state" role="alert">
      <p className="error-state__message">{message}</p>
      {code && <p className="error-state__code">Error code: {code}</p>}
      <button type="button" onClick={onRetry}>
        Try again
      </button>
    </div>
  );
}
