// Lists available quizzes from GET /api/quizzes/
window.QuizList = function QuizList({ onSelect }) {
  const [quizzes, setQuizzes] = React.useState([]);
  const [error, setError] = React.useState("");

  React.useEffect(() => {
    window.api("/api/quizzes/")
      .then((data) => setQuizzes(data.quizzes))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <section>
      <h2>Available Quizzes</h2>
      {error && <p className="error">{error}</p>}
      {quizzes.length === 0 && !error && (
        <p className="hint">No quizzes yet. Run: python manage.py seed_demo</p>
      )}
      {quizzes.map((quiz) => (
        <div className="card" key={quiz.id}>
          <h3>{quiz.title}</h3>
          <p>{quiz.description}</p>
          <p className="hint">{quiz.questionCount} questions</p>
          <button onClick={() => onSelect(quiz.id)}>Start Quiz</button>
        </div>
      ))}
    </section>
  );
};
