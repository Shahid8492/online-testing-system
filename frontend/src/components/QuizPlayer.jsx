// Loads a quiz, collects answers, submits for grading, shows the result.
window.QuizPlayer = function QuizPlayer({ quizId, onDone, onBack }) {
  const [quiz, setQuiz] = React.useState(null);
  const [answers, setAnswers] = React.useState({});
  const [result, setResult] = React.useState(null);
  const [error, setError] = React.useState("");

  React.useEffect(() => {
    window.api("/api/quizzes/" + quizId + "/")
      .then(setQuiz)
      .catch((err) => setError(err.message));
  }, [quizId]);

  async function submit() {
    setError("");
    try {
      const data = await window.api("/api/quizzes/" + quizId + "/submit", {
        method: "POST",
        body: JSON.stringify({ answers }),
      });
      setResult(data);
    } catch (err) {
      setError(err.message);
    }
  }

  if (error) return <section className="card"><p className="error">{error}</p></section>;
  if (!quiz) return <section className="card"><p>Loading quiz…</p></section>;

  if (result) {
    return (
      <section className="card">
        <h2>Result: {result.quizTitle}</h2>
        <p>You scored <b>{result.score} / {result.total}</b> ({result.percentage}%)</p>
        {result.breakdown.map((item) => (
          <div key={item.questionId}>
            <p><b>{item.question}</b></p>
            <p className={item.isCorrect ? "correct" : "wrong"}>
              Your answer: {item.yourChoice || "(not answered)"}
              {!item.isCorrect && " — Correct answer: " + item.correctChoice}
            </p>
          </div>
        ))}
        <button onClick={onDone}>View My Results</button>
        <button className="secondary" onClick={onBack}>Back to Quizzes</button>
      </section>
    );
  }

  const answered = Object.keys(answers).length;
  return (
    <section>
      <div className="card">
        <h2>{quiz.title}</h2>
        <p>{quiz.description}</p>
        <p className="hint">Answered {answered} of {quiz.questions.length}</p>
      </div>
      {quiz.questions.map((question, index) => (
        <div className="card" key={question.id}>
          <p><b>Q{index + 1}. {question.text}</b></p>
          {question.choices.map((choice) => (
            <label key={choice.id}
              className={"choice" + (answers[question.id] === choice.id ? " selected" : "")}>
              <input
                type="radio"
                name={"question-" + question.id}
                checked={answers[question.id] === choice.id}
                onChange={() => setAnswers({ ...answers, [question.id]: choice.id })}
              />{" "}
              {choice.text}
            </label>
          ))}
        </div>
      ))}
      <button onClick={submit}>Submit Quiz</button>
      <button className="secondary" onClick={onBack}>Cancel</button>
    </section>
  );
};
