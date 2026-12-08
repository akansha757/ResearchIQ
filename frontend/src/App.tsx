

import { useState } from "react";
import "./App.css";

const API_BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [topic, setTopic] = useState("");

  // SIGN UP STATES
  const [fullName, setFullName] = useState("");
  const [signupEmail, setSignupEmail] = useState("");
  const [signupPassword, setSignupPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  // LOGIN STATES
  const [loginEmail, setLoginEmail] = useState("");
  const [loginPassword, setLoginPassword] = useState("");

  // COMMON STATES
  const [token, setToken] = useState("");
  const [isLogin, setIsLogin] = useState(false);
  const [showPassword, setShowPassword] = useState(false);

  // REGISTER FUNCTION
  const handleRegister = async () => {
    if (!fullName.trim() || !signupEmail.trim() || !signupPassword) {
      alert("Please fill all fields.");
      return;
    }

    if (signupPassword !== confirmPassword) {
      alert("Passwords do not match!");
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/auth/register`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          full_name: fullName,
          email: signupEmail,
          password: signupPassword,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : JSON.stringify(data.detail || "Registration failed")
        );
      }

      alert("Account created successfully! Please login.");

      setLoginEmail(signupEmail);
      setLoginPassword("");
      setSignupPassword("");
      setConfirmPassword("");
      setIsLogin(true);

    } catch (error) {
      console.error("Registration error:", error);
      alert(
        error instanceof Error
          ? error.message
          : "Registration failed. Please try again."
      );
    }
  };

  // LOGIN FUNCTION
  const handleLogin = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          email: loginEmail,
          password: loginPassword,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Login failed");
      }

      setToken(data.access_token);
      alert("Login successful!");

    } catch (error) {
      console.error("Login error:", error);
      alert(
        error instanceof Error
          ? error.message
          : "Login failed. Please check your credentials."
      );
    }
  };

  // RESEARCH FUNCTION
  const handleResearch = async () => {
    if (!topic.trim()) {
      alert("Please enter a research topic.");
      return;
    }

    if (!token) {
      alert("Please login before starting research.");
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/research/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Bearer ${token}`,
        },
        body: JSON.stringify({ topic: topic }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Research failed");
      }

      alert("Research completed successfully!");
      console.log("Research Result:", data);

    } catch (error) {
      console.error("Research error:", error);
      alert("Unable to complete research. Please try again.");
    }
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="logo">
          <span className="logo-icon">R</span>
          <span>ResearchIQ</span>
        </div>

        <p className="menu-label">WORKSPACE</p>

        <nav>
          <a className="nav-item active" href="#dashboard">
            <span>▦</span> Dashboard
          </a>
          <a className="nav-item" href="#research">
            <span>⌕</span> New Research
          </a>
          <a className="nav-item" href="#history">
            <span>◷</span> Research History
          </a>
          <a className="nav-item" href="#saved">
            <span>☆</span> Saved Reports
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="user-avatar">A</div>
          <div>
            <strong>Akansha Koli</strong>
            <p>Researcher</p>
          </div>
        </div>
      </aside>

      <main className="main-content" id="dashboard">
        <header className="topbar">
          <span>Workspace / Dashboard</span>
          <div className="topbar-right">
            <span className="status-dot"></span>
            AI Research Assistant
          </div>
        </header>

        <section className="welcome-section">
          <p className="eyebrow">YOUR AI RESEARCH WORKSPACE</p>
          <h1>
            Research smarter. <span>Discover more.</span>
          </h1>
          <p className="welcome-description">
            Turn complex topics into clear insights with AI-powered research.
          </p>
        </section>

        {/* AUTHENTICATION SECTION */}
        <section className="research-card">
          <div className="card-heading">
            <div>
              <p className="eyebrow">
                {isLogin ? "WELCOME BACK" : "CREATE ACCOUNT"}
              </p>
              <h2>
                {isLogin ? "Login to ResearchIQ" : "Sign Up for ResearchIQ"}
              </h2>
            </div>
          </div>

          {!isLogin && (
            <input
              type="text"
              placeholder="Enter your full name"
              value={fullName}
              onChange={(event) => setFullName(event.target.value)}
            />
          )}

          <input
            type="email"
            placeholder="Enter your email"
            value={isLogin ? loginEmail : signupEmail}
            onChange={(event) =>
              isLogin
                ? setLoginEmail(event.target.value)
                : setSignupEmail(event.target.value)
            }
          />

          <input
            type={showPassword ? "text" : "password"}
            placeholder={isLogin ? "Enter your password" : "Create a password"}
            value={isLogin ? loginPassword : signupPassword}
            onChange={(event) =>
              isLogin
                ? setLoginPassword(event.target.value)
                : setSignupPassword(event.target.value)
            }
          />

          {!isLogin && (
            <input
              type={showPassword ? "text" : "password"}
              placeholder="Confirm your password"
              value={confirmPassword}
              onChange={(event) => setConfirmPassword(event.target.value)}
            />
          )}

          <label className="password-toggle">
            <input
              type="checkbox"
              checked={showPassword}
              onChange={(event) => setShowPassword(event.target.checked)}
            />
            Show password
          </label>

          <button onClick={isLogin ? handleLogin : handleRegister}>
            {isLogin ? "Login" : "Create Account"}
          </button>

          <p className="auth-switch">
            {isLogin
              ? "Don't have an account? "
              : "Already have an account? "}

            <span
              onClick={() => {
                setIsLogin(!isLogin);
                setShowPassword(false);
              }}
            >
              {isLogin ? "Sign Up" : "Login"}
            </span>
          </p>
        </section>

        {/* RESEARCH SECTION */}
        <section className="research-card" id="research">
          <div className="card-heading">
            <div>
              <p className="eyebrow">START EXPLORING</p>
              <h2>What do you want to research?</h2>
            </div>
            <span className="sparkle">✦</span>
          </div>

          <textarea
            value={topic}
            onChange={(event) => setTopic(event.target.value)}
            placeholder="Example: Impact of Artificial Intelligence on healthcare..."
          />

          <div className="research-footer">
            <span>✦ AI-powered research and analysis</span>
            <button onClick={handleResearch}>
              Start Research <span>→</span>
            </button>
          </div>
        </section>

        {/* WORKSPACE STATISTICS */}
        <section className="stats-section">
          <div className="section-heading">
            <h2>Your workspace</h2>
            <span>Overview</span>
          </div>

          <div className="stats-grid">
            <div className="stat-card">
              <span className="stat-icon purple">⌕</span>
              <p>Total Research</p>
              <h3>0</h3>
              <small>Research projects created</small>
            </div>

            <div className="stat-card">
              <span className="stat-icon blue">▤</span>
              <p>Sources Analyzed</p>
              <h3>0</h3>
              <small>Articles collected</small>
            </div>

            <div className="stat-card">
              <span className="stat-icon green">✧</span>
              <p>Reports Generated</p>
              <h3>0</h3>
              <small>AI research reports</small>
            </div>
          </div>
        </section>

        {/* RECENT RESEARCH */}
        <section className="recent-section" id="history">
          <div className="section-heading">
            <h2>Recent research</h2>
            <span>View all →</span>
          </div>

          <div className="empty-state">
            <div className="empty-icon">⌕</div>
            <h3>Your research journey starts here</h3>
            <p>
              Enter a topic above to generate your first AI-powered research.
            </p>
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
