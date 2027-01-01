import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import "./Login.css";

function Login() {
  const [showPassword, setShowPassword] = useState(false);

  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  // const submitLogin = (e) => {
  //   // this function is called on login click
  //   e.preventDefault()
  //   console.log('I am logged in')

  //   // call API here
  //   // inside 200 - success store user object in local storage
  //   // redirect user to /home using history.push
  // }

  const submitLogin = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:5000/login_validation", {
        method: "POST",
        headers: {
          "content-Type": "application/json",
        },
        body: JSON.stringify({
          email,
          password,
        }),
      });

      const data = await response.json();
      if (response.status === 200) {
        localStorage.setItem("user", JSON.stringify(data.user));
        navigate("/home");
      } else {
        alert(data.message);
      }
    } catch (error) {
      console.log("Login error:", error);
      alert("Unable to connect to server");
    }
  };

  return (
    <div className="login-container">
      <div className="login-left">
        <div className="brand">
          <span className="brand-icon">₹</span>
          <span>SpendWise</span>
        </div>
        <div className="welcome-content">
          <h1>Take control of your money</h1>
          <p>
            Track your expenses, manage your budget and achieve your financial
            goals with SpendWise.
          </p>

          <div className="feature">
            <span>✓</span> Smart Expence Tracking
          </div>

          <div className="feature">
            <span>✓</span> Better Financial Planning
          </div>

          <div className="feature">
            <span>✓</span> Track Your Financial Goals
          </div>
        </div>

        <p className="left-footer">Make every rupee count.</p>
      </div>

      <div className="login-right">
        <div className="login-card">
          <h2>Welcome Back!</h2>

          <p className="login-subtitle">
            Enter your details to access your account.
          </p>

          <form onSubmit={submitLogin}>
            <div className="input-group">
              <label>Email Address :</label>
              <input
                type="email"
                placeholder="Please enter your Email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="input-group">
              <label>Password :</label>

              <div className="password-field">
                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="Enter your Password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                />

                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                >
                  {showPassword ? "hide" : "show"}
                </button>
              </div>
            </div>

            {/* <div className="login-option">
              <label className="remember">
                <input type="checkbox" />
                  Remember me
                <a href="#">   Forget Password</a>
              </label>
            </div> */}

            <button className="login-button" type="submit">
              Login to account
            </button>
          </form>

          <p className="signup-link">
            Dont't have an account?
            <Link to="/signup">Create Account</Link>
          </p>
        </div>
      </div>
    </div>
  );
}
export default Login;
