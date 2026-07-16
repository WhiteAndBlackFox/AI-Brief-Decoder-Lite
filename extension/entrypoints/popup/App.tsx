import { useState } from 'react';
import { BriefForm } from '@/components/BriefForm';
import { ErrorState } from '@/components/ErrorState';
import { LoadingState } from '@/components/LoadingState';
import { ResultView } from '@/components/ResultView';
import { useDecodeBrief } from '@/hooks/use-decode-brief';
import './App.css';

function App() {
  const [text, setText] = useState('');
  const { state, submit } = useDecodeBrief();

  function handleSubmit() {
    void submit(text);
  }

  return (
    <div className="app">
      <header className="app__header">
        <h1>AI Brief Decoder</h1>
      </header>

      <BriefForm
        text={text}
        onTextChange={setText}
        onSubmit={handleSubmit}
        disabled={state.kind === 'loading'}
      />

      {state.kind === 'loading' && <LoadingState />}
      {state.kind === 'error' && (
        <ErrorState message={state.message} code={state.code} onRetry={handleSubmit} />
      )}
      {state.kind === 'result' && <ResultView result={state.result} />}
    </div>
  );
}

export default App;
