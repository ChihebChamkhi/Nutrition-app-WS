import React, { useState } from 'react';
import './QueryInput.css';

function QueryInput({ onQuery, loading, onCancel }) {
  const [question, setQuestion] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (question.trim() && !loading) {
      onQuery(question);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="query-form">
      <div className="input-group">
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Exemple : Quels sont les aliments riches en protéines pour les sportifs ?"
          rows="3"
          disabled={loading}
          className="question-input"
        />
      </div>
      
      <div className="example-questions">
        <p className="examples-label">Questions d'exemple :</p>
        <div className="example-buttons">
        
          <button
            type="button"
            className="example-btn"
            onClick={() => setQuestion("Que recommander pour un régime végétarien ?")}
            disabled={loading}
          >
            Régimes
          </button>
          
        </div>
      </div>
      
      <div className="button-group">
        <button
          type="submit"
          disabled={!question.trim() || loading}
          className="submit-btn"
        >
          {loading ? '⏳ Recherche en cours...' : '🔍 Rechercher'}
        </button>
        
        {loading && (
          <button
            type="button"
            onClick={onCancel}
            className="cancel-btn"
          >
            ❌ Annuler
          </button>
        )}
      </div>
    </form>
  );
}

export default QueryInput;

