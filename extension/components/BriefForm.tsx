interface BriefFormProps {
  text: string;
  onTextChange: (text: string) => void;
  onSubmit: () => void;
  disabled: boolean;
}

export function BriefForm({ text, onTextChange, onSubmit, disabled }: BriefFormProps) {
  return (
    <form
      className="brief-form"
      onSubmit={(event) => {
        event.preventDefault();
        onSubmit();
      }}
    >
      <label className="brief-form__label" htmlFor="brief-text">
        Client brief or task description
      </label>
      <textarea
        id="brief-text"
        className="brief-form__textarea"
        placeholder="Paste a client brief or task description..."
        value={text}
        onChange={(event) => onTextChange(event.target.value)}
        rows={8}
        disabled={disabled}
      />
      <div className="brief-form__footer">
        <span className="brief-form__count">{text.length} chars</span>
        <button type="submit" disabled={disabled || text.trim().length === 0}>
          {disabled ? 'Decoding…' : 'Decode brief'}
        </button>
      </div>
    </form>
  );
}
