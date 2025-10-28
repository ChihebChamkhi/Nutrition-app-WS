import React, { useState } from 'react';
import './App.css';
import QueryInput from './components/QueryInput';
import ResultsDisplay from './components/ResultsDisplay';
import Header from './components/Header';

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [abortController, setAbortController] = useState(null);

  const handleQuery = async (question) => {
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      // Create an AbortController for timeout
      const controller = new AbortController();
      setAbortController(controller);
      const timeoutId = setTimeout(() => controller.abort(), 30000); // 30 second timeout

      const response = await fetch('http://localhost:8000/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question }),
        signal: controller.signal
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Erreur lors de la requête');
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      if (err.name === 'AbortError') {
        setError('La requête a pris trop de temps. Veuillez réessayer.');
      } else if (err.name === 'TypeError' && err.message.includes('fetch')) {
        setError('Impossible de se connecter au serveur. Vérifiez que le backend est démarré.');
      } else {
        setError(err.message || 'Une erreur est survenue');
      }
      console.error('Error:', err);
    } finally {
      setLoading(false);
      setAbortController(null);
    }
  };

  const handleCancel = () => {
    if (abortController) {
      abortController.abort();
      setLoading(false);
      setAbortController(null);
    }
  };

  return (
    <div className="App">
      <Header />
      <main className="main-content">
        <div className="container">
          <div className="search-section">
            <h2>Posez votre question en français</h2>
            <p className="subtitle">
              Recherchez des informations sur la nutrition, les allergies, les régimes alimentaires et plus encore
            </p>
            
            <QueryInput onQuery={handleQuery} loading={loading} onCancel={handleCancel} />
            
            {error && (
              <div className="error-message">
                <p>⚠️ {error}</p>
              </div>
            )}
          </div>

          <ResultsDisplay results={results} loading={loading} />
        </div>
      </main>
    </div>
  );
}

export default App;

