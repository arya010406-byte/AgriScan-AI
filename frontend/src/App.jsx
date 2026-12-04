
import { useState } from 'react';
import './App.css';
import Auth from './Auth';

function App() {
  const [selectedCrop, setSelectedCrop] = useState('');
  const [selectedImage, setSelectedImage] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const [showAuth, setShowAuth] = useState(false);
  const [loggedInUser, setLoggedInUser] = useState(
    sessionStorage.getItem('username') || ''
  );

  const scrollToSection = (id) => {
    document.getElementById(id)?.scrollIntoView({
      behavior: 'smooth',
    });
  };

  const openLogin = () => {
    setError('');
    setShowAuth(true);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const openDiagnosis = () => {
    if (!loggedInUser) {
      openLogin();
      return;
    }

    scrollToSection('diagnosis');
  };

  const handleLoginSuccess = (username) => {
    setLoggedInUser(username);
    setShowAuth(false);

    setTimeout(() => {
      scrollToSection('diagnosis');
    }, 200);
  };

  const handleLogout = () => {
    sessionStorage.removeItem('accessToken');
    sessionStorage.removeItem('refreshToken');
    sessionStorage.removeItem('username');

    setLoggedInUser('');
    setResult(null);
    setSelectedImage(null);
    setError('');
    setShowAuth(false);
  };

  const handleDiagnosis = async () => {
    if (!loggedInUser) {
      openLogin();
      return;
    }

    if (!selectedCrop) {
      setError('Please select a crop.');
      return;
    }

    if (!selectedImage) {
      setError('Please upload a leaf image.');
      return;
    }

    setLoading(true);
    setError('');
    setResult(null);

    const formData = new FormData();
    formData.append('crop', selectedCrop);
    formData.append('image', selectedImage);

    try {
      const response = await fetch(
        'https://agriscan-ai-djz8.onrender.com/api/diagnosis/predict/',
        {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${sessionStorage.getItem('accessToken')}`,
          },
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Diagnosis failed.');
      }

      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // Show Login / Signup page
  if (showAuth) {
    return (
      <Auth
        onBack={() => setShowAuth(false)}
        onLoginSuccess={handleLoginSuccess}
      />
    );
  }

  return (
    <div className="home">

      {/* NAVBAR */}
      <nav className="navbar">
        <div className="logo">🌱 AgriScan AI</div>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#how-it-works">How It Works</a>
          <a href="#about">About</a>
          <a href="#contact">Contact</a>
        </div>

        {loggedInUser ? (
          <button
            type="button"
            className="login-btn"
            onClick={handleLogout}
          >
            Logout ({loggedInUser})
          </button>
        ) : (
          <button
            type="button"
            className="login-btn"
            onClick={openLogin}
          >
            Login
          </button>
        )}
      </nav>

      {/* HERO */}
      <section className="hero" id="home">
        <div className="hero-content">
          <span className="hero-tag">
            🌿 AI-POWERED AGRICULTURE
          </span>

          <h1>
            Healthy Crops,
            <br />
            <span>Smarter Farming.</span>
          </h1>

          <p>
            Empowering farmers with artificial intelligence.
            Detect crop diseases early, understand plant health,
            and make smarter farming decisions.
          </p>

          <div className="hero-buttons">
            <button
              className="start-btn"
              onClick={openDiagnosis}
            >
              Start Diagnosis →
            </button>

            <button
              className="explore-btn"
              onClick={() => scrollToSection('features')}
            >
              Explore Features
            </button>
          </div>
        </div>
      </section>

      {/* CROPS */}
      <section className="crops-section" id="features">
        <div className="section-heading">
          <span>OUR SUPPORTED CROPS</span>
          <h2>Smart Care for Your Crops</h2>
          <p>
            Explore our AI-powered disease detection for
            different agricultural crops.
          </p>
        </div>

        <div className="crop-grid">
          <div className="crop-card">
            <div className="crop-image cotton-image"></div>
            <h3>Cotton</h3>
            <p>Detect cotton leaf diseases and protect crop health.</p>
          </div>

          <div className="crop-card">
            <div className="crop-image groundnut-image"></div>
            <h3>Groundnut</h3>
            <p>Identify groundnut diseases with AI-powered analysis.</p>
          </div>

          <div className="crop-card">
            <div className="crop-image wheat-image"></div>
            <h3>Wheat</h3>
            <p>Monitor wheat health and detect diseases early.</p>
          </div>
        </div>
      </section>

      {/* HOW IT WORKS */}
      <section className="how-section" id="how-it-works">
        <div className="section-heading">
          <span>HOW IT WORKS</span>
          <h2>Crop Diagnosis in Three Simple Steps</h2>
          <p>
            Identify possible crop diseases using our AI-powered
            diagnosis system.
          </p>
        </div>

        <div className="how-grid">
          <div className="how-card">
            <div className="how-icon">📸</div>
            <span className="step-number">STEP 01</span>
            <h3>Upload a Leaf Image</h3>
            <p>
              Select your crop and upload a clear photograph of its leaf.
            </p>
          </div>

          <div className="how-card">
            <div className="how-icon">🧠</div>
            <span className="step-number">STEP 02</span>
            <h3>AI Image Analysis</h3>
            <p>
              Our AI checks whether the image contains a leaf and
              analyzes possible diseases.
            </p>
          </div>

          <div className="how-card">
            <div className="how-icon">🌱</div>
            <span className="step-number">STEP 03</span>
            <h3>View Diagnosis</h3>
            <p>
              View the predicted disease and the model's confidence scores.
            </p>
          </div>
        </div>
      </section>

      {/* ABOUT */}
      <section className="about-section" id="about">
        <div className="about-content">
          <span>ABOUT AGRISCAN AI</span>

          <h2>
            Technology for a Healthier Agricultural Future
          </h2>

          <p>
            AgriScan AI is an intelligent crop disease detection
            platform designed to help farmers identify plant
            diseases using artificial intelligence.
          </p>

          <p>
            Simply upload a leaf photograph, select your crop,
            and let our AI model analyze the image to identify
            possible diseases.
          </p>

          <div className="about-points">
            <div>✓ AI-powered disease detection</div>
            <div>✓ Instant diagnosis results</div>
            <div>✓ Support for three major crops</div>
          </div>
        </div>
      </section>

      {/* DIAGNOSIS */}
      <section className="diagnosis-section" id="diagnosis">
        <div className="diagnosis-heading">
          <span>AI DISEASE DETECTION</span>
          <h2>Check Your Crop Health</h2>
          <p>
            Upload a leaf image and let AgriScan AI analyze your crop
            for possible diseases.
          </p>
        </div>

        <div className="diagnosis-box">
          <h3>Start Your Diagnosis</h3>

          {!loggedInUser ? (
            <div className="login-required">
              <p>
                🔒 Please login to access AI Crop Disease Detection.
              </p>

              <button
                className="start-btn"
                onClick={openLogin}
              >
                Login to Continue →
              </button>
            </div>
          ) : (
            <>
              <label>Select Your Crop</label>

              <select
                value={selectedCrop}
                onChange={(e) => setSelectedCrop(e.target.value)}
              >
                <option value="">Choose a crop</option>
                <option value="cotton">Cotton</option>
                <option value="groundnut">Groundnut</option>
                <option value="wheat">Wheat</option>
              </select>

              <label>Upload Leaf Image</label>

              <input
                type="file"
                accept="image/*"
                onChange={(e) => {
                  const file = e.target.files[0];

                  if (file && !file.type.startsWith('image/')) {
                    setError('Please select a valid image file.');
                    setSelectedImage(null);
                    setResult(null);
                    return;
                  }

                  if (file && file.size > 5 * 1024 * 1024) {
                    setError('Image size must be less than 5 MB.');
                    setSelectedImage(null);
                    setResult(null);
                    return;
                  }

                  setError('');
                  setResult(null);
                  setSelectedImage(file || null);
                }}
              />

              {selectedImage && (
                <div className="image-preview">
                  <p>Selected Leaf Image:</p>
                  <img
                    src={URL.createObjectURL(selectedImage)}
                    alt="Selected leaf"
                  />
                </div>
              )}

              <button
                className="start-btn"
                onClick={handleDiagnosis}
                disabled={loading}
              >
                {loading ? 'Analyzing...' : 'Analyze Image →'}
              </button>
            </>
          )}

          {error && (
            <p style={{ color: 'red', marginTop: '15px' }}>
              {error}
            </p>
          )}

          {result && (
            <div className="result-box">
              <h3>Diagnosis Result</h3>

              <p>
                <strong>Crop:</strong> {result.crop}
              </p>

              <p>
                <strong>Disease Detected:</strong> {result.disease}
              </p>

              <p>
                <strong>Leaf Validation:</strong> Valid Leaf
              </p>

              <p>
                <strong>Leaf Confidence:</strong>{' '}
                {result.leaf_confidence}%
              </p>

              <div className="confidence-bar">
                <div
                  className="confidence-fill"
                  style={{
                    width: `${result.leaf_confidence}%`,
                  }}
                ></div>
              </div>

              <p>
                <strong>Disease Confidence:</strong>{' '}
                {result.confidence}%
              </p>

              <div className="confidence-bar">
                <div
                  className="confidence-fill"
                  style={{
                    width: `${result.confidence}%`,
                  }}
                ></div>
              </div>

              <div className="result-disclaimer">
                <strong>Important Note</strong>
                <p>
                  This result is an AI-generated prediction, not a
                  confirmed agricultural diagnosis. Please verify
                  the result with an agricultural expert before
                  taking action.
                </p>
              </div>
            </div>
          )}
        </div>
      </section>

      {/* CONTACT */}
      <section className="contact-section" id="contact">
        <div className="contact-content">
          <span>GET IN TOUCH</span>
          <h2>Let's Build a Healthier Farming Future</h2>
          <p>
            Have questions about AgriScan AI? Explore our AI-powered
            crop disease detection platform and help us make farming
            smarter.
          </p>

          <button
            className="start-btn"
            onClick={openDiagnosis}
          >
            Try AI Diagnosis →
          </button>
        </div>
      </section>

      {/* FOOTER */}
      <footer className="footer">
        <div className="footer-content">
          <div className="footer-brand">
            <h2>🌱 AgriScan AI</h2>
            <p>
              Smarter crop health monitoring through artificial
              intelligence.
            </p>
          </div>

          <div className="footer-links">
            <h3>Quick Links</h3>
            <a href="#home">Home</a>
            <a href="#features">Features</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
            <a href="#how-it-works">How It Works</a>
          </div>
        </div>

        <div className="footer-bottom">
          © 2026 AgriScan AI. All rights reserved.
        </div>
      </footer>
    </div>
  );
}

export default App;
