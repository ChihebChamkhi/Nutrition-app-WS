import React, { useState } from 'react';
import './ResultsDisplay.css';

function ResultsDisplay({ results, loading }) {
  const [activeTab, setActiveTab] = useState('results');

  if (loading) {
    return (
      <div className="results-container">
        <div className="loading-state">
          <div className="spinner"></div>
          <p>Génération de la requête SPARQL et recherche dans l'ontologie...</p>
        </div>
      </div>
    );
  }

  if (!results) {
    return (
      <div className="results-container">
        <div className="empty-state">
          <p>🎯 Posez une question pour commencer votre recherche</p>
        </div>
      </div>
    );
  }

  const bindings = results.results?.results?.bindings || [];
  const variables = results.results?.head?.vars || [];

  return (
    <div className="results-container">
      <div className="tabs">
        <button
          className={activeTab === 'results' ? 'tab active' : 'tab'}
          onClick={() => setActiveTab('results')}
        >
          Résultats ({bindings.length})
        </button>
        <button
          className={activeTab === 'query' ? 'tab active' : 'tab'}
          onClick={() => setActiveTab('query')}
        >
          Requête SPARQL
        </button>
      </div>

      <div className="tab-content">
        {activeTab === 'results' && (
          <div className="results-content">
            {bindings.length === 0 ? (
              <div className="no-results">
                <p>🔍 Aucun résultat trouvé</p>
                <p>Essayez de reformuler votre question ou consultez la requête SPARQL générée.</p>
              </div>
            ) : (
              <div className="results-table">
                <table>
                  <thead>
                    <tr>
                      {variables.map((varName, index) => (
                        <th key={index}>{varName}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {bindings.map((binding, index) => (
                      <tr key={index}>
                        {variables.map((varName) => {
                          const value = binding[varName];
                          if (!value) return <td key={varName}>-</td>;
                          
                          return (
                            <td key={varName}>
                              {value.type === 'uri' ? (
                                <a href={value.value} target="_blank" rel="noopener noreferrer">
                                  {extractName(value.value)}
                                </a>
                              ) : (
                                value.value
                              )}
                            </td>
                          );
                        })}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        )}

        {activeTab === 'query' && (
          <div className="query-content">
            <pre className="sparql-query">{results.sparql_query}</pre>
          </div>
        )}
      </div>
    </div>
  );
}

function extractName(uri) {
  // Extract the last meaningful part of the URI
  const parts = uri.split('/');
  const name = parts[parts.length - 1];
  return name.replace(/[#_]/g, ' ').trim();
}

export default ResultsDisplay;

