# Waiting Time Prediction

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-%23000.svg?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)

Predicting restaurant and queue waiting times using machine learning based on real-world factors like queue length, reservation counts, and environmental conditions.

## 📌 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Dataset](#-dataset)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

## ✨ Features
- **Accurate Predictions:** Uses a trained Scikit-learn model to estimate waiting times.
- **Factor Analysis:** Considers queue length, reservation count, available tables, avg serving time, group size, weather, and more.
- **REST API:** Easily integrable via a Flask-based API endpoint.
- **Data Visualization:** Comprehensive analysis of data distributions and correlations.

## 🛠 Tech Stack
- **Language:** Python
- **Libraries:** Pandas, Scikit-learn, Joblib, Seaborn, Matplotlib
- **Framework:** Flask (for API deployment)
- **Model Storage:** Pickle (`.pkl`)

## 📂 Project Structure
```
├── data/
│   ├── waiting_time_dataset_with_ampm.csv   # Dataset used for training
│   └── sata set link.txt                    # Source link for the dataset
├── deploy/
│   └── api.py                               # Flask API for model serving
├── stimated queue waiting time/
│   └── video3827843272.mp4                  # Demo/Presentation video
├── mdoel.ipynb                              # Model training & EDA
├── mdoel 2.ipynb                            # Alternative model experiments
├── mdoel 3.ipynb                            # Further refinements
├── waiting_time_model.pkl                   # Trained model weights
└── requirements.txt                         # Project dependencies
```

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/MahmouddSalama/time-waiting-prediction.git
   cd time-waiting-prediction
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the API
To start the Flask server for real-time predictions:
```bash
python deploy/api.py
```
The server will start at `http://127.0.0.1:5000/`.

### Training the Model
You can explore the Jupyter Notebooks (`mdoel.ipynb`) to see the data processing and model training steps.

## 📡 API Documentation

### Predict Waiting Time
- **Endpoint:** `/predict`
- **Method:** `POST`
- **Payload (Form Data):**
  - `Queue_Length`: Current number of people in line.
  - `Reservation_Count`: Number of active reservations.
  - `Available_Tables`: Number of free tables.
  - `Avg_Serving_Time`: Average time spent per group.
  - `Group_Size`: Size of the incoming group.
  - `Peak_Hour`: 1 if peak hour, else 0.
  - `Weather`: Weather condition (e.g., Sunny, Cloudy).
  - `Employee_Count`: Number of staff members working.
  - `Event_Nearby`: 1 if there's a nearby event, else 0.
  - `Holiday`: 1 if it's a holiday, else 0.
  - `Historical_Queue_Avg`: Historical average queue size.
  - `Customer_Ratings`: Average restaurant rating.
  - `Location_Type`: Type of location (e.g., Downtown, Mall).
  - `AM_PM`: Time period (AM or PM).

- **Response:**
  ```json
  {
    "predicted_waiting_time": 25.4
  }
  ```

## 📊 Dataset
The model is trained on a dataset containing historical waiting times influenced by various external and internal parameters. You can find the raw data in `data/waiting_time_dataset_with_ampm.csv`.

## 🤝 Contributing
Contributions are welcome! Please follow these steps:
1. Fork the project.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

## ✉️ Contact
**Mahmoud Salama** - [GitHub](https://github.com/MahmouddSalama)
Project Link: [https://github.com/MahmouddSalama/time-waiting-prediction](https://github.com/MahmouddSalama/time-waiting-prediction)

---
*Note: This project was developed as part of a machine learning study on urban wait-time dynamics.*
