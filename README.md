# 🏁 F1 Race Winner Predictor: From Local Script to Global Container

## 👋 The Hook

You know what is worse than a bad prediction model? A great prediction model that nobody else can run because of the dreaded: _"Well, it works on my machine!"_

This project bridges the gap between Data Science and MLOps. It is a lightweight Streamlit web application that predicts an F1 driver's probability of winning a race based on their starting grid position and the historical difficulty of the circuit (e.g., passing at Monaco vs. Monza).

More importantly, this entire application is **Dockerized**. It is packaged into a standardized Linux container, meaning it is mathematically guaranteed to run perfectly on any server, anywhere in the world, in under 60 seconds.

## 🧠 The Engineering Philosophy (Or, "Why isn't this 5,000 lines of code?")

When building this, I deliberately avoided the junior trap of trying to simulate absolute race physics (wind speed, exact fuel weight, tire compounds). Instead, I focused on two senior engineering principles:

1. **Modeling the Deltas:** Rather than simulating a full 3D race, the inference engine models the _relative differences_. It uses an exponential decay algorithm (`numpy.exp`) to calculate the baseline win probability from a grid slot, then applies a dynamic track-difficulty multiplier (because P5 at Spa is salvageable; P5 at Monaco is game over).
2. **Library Leverage:** Complexity of thought > volume of code. By leveraging the highly optimized C-code hidden inside `numpy`, I solved a complex probability matrix in just a few lines of Python.

## 🐳 The DevOps Strategy: Docker Layer Caching

If you look at the `Dockerfile` in this repository, you will notice a specific architectural choice: I copy and install the `requirements.txt` _before_ injecting the main application code.

This takes advantage of **Docker Layer Caching**. By caching the heavy library downloads (Streamlit, Pandas, NumPy), any subsequent updates I make to the `app.py` script will rebuild in milliseconds rather than making the container redownload 200MB of Python libraries every time.

## 🛠️ The Tech Stack

- **Web UI:** `Streamlit`
- **Data & Math Engine:** `Pandas`, `NumPy`
- **MLOps / Deployment:** `Docker` (Alpine Linux Base)

## 🚀 Run it yourself (No Python required!)

You do not need to worry about Python versions, virtual environments, or missing dependencies. You just need Docker installed on your machine.

**1. Clone this repository:**

```bash
git clone [https://github.com/Pratham-R-Gowda/F1_race_winning_simulator.git](https://github.com/Pratham-R-Gowda/F1_race_winning_simulator.git)
cd your-repo-name
```
