# 🏎️ F1 RaceVision

An interactive Formula 1 Race Analytics Dashboard built using Python, Streamlit, FastF1, OpenF1, Pandas and Plotly.

## 📌 Project Overview

F1 RaceVision allows users to explore historical Formula 1 race data, compare driver and constructor performance, analyze lap timings and visualize car telemetry and racing circuits.

The application retrieves real-world racing data through APIs and presents it using interactive charts and a Formula 1-inspired dark theme.

## 🚀 Features

- Season and Grand Prix selection
- Race winner and team statistics
- Race results leaderboard
- Driver points comparison
- Starting grid vs finishing position
- Constructor performance analysis
- Fastest lap analysis
- Lap-by-lap performance comparison
- Car speed analysis
- Throttle analysis
- Racing circuit visualization
- Custom red and black dashboard theme
- Data caching and exception handling

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web dashboard |
| FastF1 | Historical race data integration |
| Jolpica F1 API | Race results and lap timings |
| OpenF1 API | Car telemetry and location data |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| Requests | REST API requests |
| CSS | Custom dashboard styling |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
f1-racevision/
├── .streamlit/
│   └── config.toml
├── app.py
├── telemetry.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/chowdaryharish03-cyber/f1-racevision.git
cd f1-racevision
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## 📊 Data Sources

- FastF1: https://docs.fastf1.dev/
- Jolpica F1: https://github.com/jolpica/jolpica-f1
- OpenF1: https://openf1.org/

## 🧠 Skills Demonstrated

- Python programming
- REST API integration
- Data cleaning and transformation
- Exploratory data analysis
- Time-series analysis
- Interactive data visualization
- Modular programming
- Exception handling
- Web application development

## ⚠️ Limitations

- Internet connectivity is required for uncached data.
- The dashboard currently supports race selection from 2020 to 2025.
- Telemetry is supported from 2023 onwards, subject to API data availability.
- Qualifying session matching may not work for every Grand Prix.
- Lap-by-lap comparison currently focuses on the top three finishers.
- External API response times and rate limits may affect performance.

## 🔮 Future Improvements

- Custom driver selection and comparison
- Tyre strategy analysis
- Pit stop performance analysis
- Championship standings
- Machine learning-based race predictions
- Automated unit testing

## 👨‍💻 Author

**Amilineni Harish**

GitHub: https://github.com/chowdaryharish03-cyber

## 📄 License

This project's source code is licensed under the MIT License.

## Disclaimer

This is an independent educational project and is not affiliated with Formula 1 or its teams. Third-party racing data is subject to the respective providers' terms.
