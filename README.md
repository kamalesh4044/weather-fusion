# 🌦️ Weather Forecast Fusion

An ultra-premium, lightweight, and real-time weather forecasting dashboard built with **Python (FastAPI)** and **Vanilla JS/CSS**. 

This project provides a beautiful, animated, and interactive interface to view live weather data and a 3-day forecast for any city in the world using the Open-Meteo API.

## ✨ Features

- **🌍 Universal City Search**: Geocoding integration allows you to search for any city globally.
- **⚡ Real-Time Data**: Instant connection to Open-Meteo's API for 3 days of historical data and 3 days of future forecasts.
- **🎨 Ultra-Premium UI/UX**: 
  - Glassmorphism design system (frosted glass panels).
  - Smooth micro-animations and glowing gradient backgrounds.
  - Interactive, dynamic charts powered by Chart.js.
- **🚀 Lightweight Backend**: Built on FastAPI, requiring zero local database or heavy machine learning models, making it incredibly fast and space-efficient.

## 🛠️ Technologies Used

- **Backend**: Python 3, FastAPI, Uvicorn, Requests
- **Frontend**: HTML5, CSS3, JavaScript, Chart.js, Jinja2
- **Data Source**: [Open-Meteo API](https://open-meteo.com/) (Free, no API key required)

## 💻 Local Installation

To run this project locally on your machine, follow these simple steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kamalesh4044/weather-fusion.git
   cd weather-fusion
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI server:**
   ```bash
   uvicorn api.main:app --host 0.0.0.0 --port 8000
   ```

5. **View the application:**
   Open your browser and navigate to `http://localhost:8000/forecast/html`.

## 🌐 Deployment (Vercel)

This project is fully configured for serverless deployment on **Vercel**:
1. Log in to your [Vercel](https://vercel.com/) dashboard.
2. Click **Add New Project** and import this GitHub repository.
3. Vercel will automatically read the provided `vercel.json` and deploy the Python FastAPI backend as a serverless function.
4. Your application will be live in seconds!

## 📜 License
This project is open-source and available under the [MIT License](LICENSE).
