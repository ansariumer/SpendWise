
import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import "./Signup.css";

function Signup() {

  const navigate = useNavigate();

  const [fname, setFname] = useState("");
  const [lname, setLname] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const handleSignup = async (e) => {
    
    e.preventDefault();

    try {
      const response = await fetch(
        "http://127.0.0.1:5000/add_user",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify({
            fname,
            lname,
            email,
            password,
          })
        }
      );

      const data = await response.json();

      if (response.status === 201) {
        localStorage.setItem("user", JSON.stringify(data.user));
            navigate("/home");
      }
      else {
        alert(data.message);
      }
    }
    catch (error) {
      console.log("Signup error: ", error);
      alert("Unable to connect to server");
    }
  };

  return (
    <div className="signup-container">

      <div className="signup-card">

        {/* Logo */}
        <div className="signup-logo">
          <span className="signup-logo-icon">₹</span>
          SpendWise
        </div>

        {/* Heading */}
        <h1>Create Account</h1>

        <p className="signup-subtitle">
          Start managing your money smarter today.
        </p>

        {/* Signup Form */}
        <form onSubmit={handleSignup}>

          <div className="signup-input-group">
            <label>First Name</label>
            <input
              type="text"
              value = {fname}
              onChange={(e) => setFname(e.target.value)}
              placeholder="Enter your first name"
              required
            />
          </div>

          <div className="signup-input-group">
            <label>Last Name</label>
            <input
              type="text"
              value={lname}
              onChange={(e) => setLname(e.target.value)}
              placeholder="Enter your last name"
              required
            />
          </div>

          <div className="signup-input-group">
            <label>Email</label>
            <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="Enter your Email"
            required
            />
          </div>

          <div className="signup-input-group">
            <label>Password</label>
            <input 
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="Enter Password"
            required
            />  
            

            <div className="signup-password-box">
              {/* <input
                type={showPassword ? "text" : "password"}
                placeholder="Create a password"
                required
              /> */}

              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
              >
                {showPassword ? "Hide" : "Show"}
              </button>
            </div>
          </div>

          <div className="signup-input-group">
            <label>Confirm Password</label>
            <input
              type="password"
              placeholder="Confirm your password"
              required
            />
          </div>

          <div className="signup-terms">
            <input type="checkbox" required />
            <span>
              I agree to the Terms & Conditions
            </span>
          </div>

          <button type="submit" className="signup-button">
            Create Account
          </button>

        </form>

        <p className="signup-login-link">
          Already have an account?
          <Link to="/login">Login</Link>
        </p>

      </div>

    </div>
  );
}

export default Signup;
