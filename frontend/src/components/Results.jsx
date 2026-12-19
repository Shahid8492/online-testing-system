// The logged-in user's past attempts from GET /api/my-results/
window.Results = function Results({ onBack }) {
  const [results, setResults] = React.useState([]);
  const [error, setError] = React.useState("");

  React.useEffect(() => {
    window.api("/api/my-results/")
      .then((data) => setResults(data.results))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <section className="card">
      <h2>My Results</h2>
      {error && <p className="error">{error}</p>}
      {results.length === 0 && !error && <p className="hint">No attempts yet. Take a quiz first.</p>}
      {results.length > 0 && (
        <table>
          <thead>
            <tr><th>Quiz</th><th>Score</th><th>Percentage</th><th>Submitted</th></tr>
          </thead>
          <tbody>
            {results.map((r) => (
              <tr key={r.attemptId}>
                <td>{r.quizTitle}</td>
                <td>{r.score} / {r.total}</td>
                <td>{r.percentage}%</td>
                <td>{new Date(r.submittedAt).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      <button className="secondary" onClick={onBack}>Back to Quizzes</button>
    </section>
  );
};
