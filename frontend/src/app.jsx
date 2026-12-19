// Root component: auth state + simple view switching (list / play / results).
function App() {
  const [user, setUser] = React.useState(null);
  const [view, setView] = React.useState("list"); // list | play | results
  const [activeQuizId, setActiveQuizId] = React.useState(null);

  React.useEffect(() => {
    window.api("/api/auth/me").then((data) => setUser(data.user)).catch(() => {});
  }, []);

  async function logout() {
    await window.api("/api/auth/logout", { method: "POST" }).catch(() => {});
    setUser(null);
    setView("list");
  }

  return (
    <div>
      <header>
        <h1>Online Testing System</h1>
        {user && (
          <div>
            <span>{user.username} </span>
            <button className="secondary" onClick={() => setView("results")}>My Results</button>
            <button className="secondary" onClick={logout}>Logout</button>
          </div>
        )}
      </header>
      <main>
        {!user && <window.AuthForm onAuth={setUser} />}
        {user && view === "list" && (
          <window.QuizList onSelect={(id) => { setActiveQuizId(id); setView("play"); }} />
        )}
        {user && view === "play" && (
          <window.QuizPlayer
            quizId={activeQuizId}
            onDone={() => setView("results")}
            onBack={() => setView("list")}
          />
        )}
        {user && view === "results" && <window.Results onBack={() => setView("list")} />}
      </main>
    </div>
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);
