// Login / register form. Demo account: student / demo12345 (after seed_demo).
window.AuthForm = function AuthForm({ onAuth }) {
  const [mode, setMode] = React.useState("login");
  const [username, setUsername] = React.useState("");
  const [password, setPassword] = React.useState("");
  const [error, setError] = React.useState("");

  async function submit(e) {
    e.preventDefault();
    setError("");
    try {
      const data = await window.api("/api/auth/" + (mode === "login" ? "login" : "register"), {
        method: "POST",
        body: JSON.stringify({ username, password }),
      });
      onAuth(data.user);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <section className="card">
      <h2>{mode === "login" ? "Login" : "Create account"}</h2>
      <form onSubmit={submit}>
        <label>Username
          <input value={username} onChange={(e) => setUsername(e.target.value)} required />
        </label>
        <label>Password
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
        </label>
        <button type="submit">{mode === "login" ? "Login" : "Register"}</button>
        <button type="button" className="secondary"
          onClick={() => setMode(mode === "login" ? "register" : "login")}>
          {mode === "login" ? "Need an account? Register" : "Already registered? Login"}
        </button>
      </form>
      {error && <p className="error">{error}</p>}
      <p className="hint">Demo login (after running seed_demo): <b>student / demo12345</b></p>
    </section>
  );
};
