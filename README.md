# 📱 Smartphone Price Prediction

This project is a **machine learning web application** that predicts smartphone prices based on various hardware and software specifications. The application leverages a **Gradient Boosting Regressor** model trained on a curated dataset of smartphone characteristics. A modern, responsive web interface built with **Flask** and **Vanilla CSS** allows users to input specifications and get instant estimated prices in Indian Rupees (₹).

---

## 🖼️ User Interface

Below is a screenshot of the prediction application interface showcasing a prediction for a Samsung Galaxy S25 device:

![Samsung S25 Prediction Interface](images/Samsung%20S25.png)

---

## 🏗️ Project Architecture & Workflow

The system is designed as an end-to-end Machine Learning pipeline consisting of data preprocessing, exploratory analysis, model evaluation, and deployment via a web API:

```mermaid
graph TD
    A[Raw Smartphone Data] --> B[Data Cleaning & Wrangling]
    B --> C[EDA & Feature Selection]
    C --> D[Log Price Transformation]
    D --> E[Train/Test Split 80/20]
    E --> F[Model Evaluation & Selection]
    F --> G[Production Model: Gradient Boosting Regressor]
    G --> H[Model Export via Joblib]
    H --> I[Flask Web Server backend]
    I --> J[Responsive User Interface]
```

### 1. Data Cleaning & Feature Engineering
- **Input Data**: Processed using scripts in the [Notebooks](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/Notebooks) folder (e.g., [Data Cleaning Smartphone Data.ipynb](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/Notebooks/Data%20Cleaning%20Smartphone%20Data.ipynb) and [Data Cleaning Round-2 Smartphone Data.ipynb](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/Notebooks/Data%20Cleaning%20Round-2%20Smartphone%20Data.ipynb)).
- **Handling Outliers & Missing Values**: Cleaned text columns (e.g., removing units from specs), resolved missing values, and created binary indicators for feature availability.
- **Log Transformation**: The target variable `price` was log-transformed (`price_log = ln(price)`) to normalize its distribution, reducing skewness and optimizing model training stability.

### 2. Feature Selection
Out of the initial dataset features, 14 key predictive specifications were selected. Irrelevant or inconsistent features (such as `rating` and `num_front_cameras`) were dropped. The finalized feature set includes:
- **Hardware**: Number of Cores, Processor Speed (GHz), RAM Capacity (GB), Internal Memory (GB).
- **Battery**: Battery Capacity (mAh), Fast Charging Available (0/1 indicator), Fast Charging Speed (W).
- **Storage**: Extended Memory Available (0/1 indicator), Extended Memory capacity (GB).
- **Display**: Screen Size (inches), Refresh Rate (Hz).
- **Camera**: Number of Rear Cameras, Primary Rear Camera Resolution (MP), Primary Front Camera Resolution (MP).

---

## 📊 Model Evaluation & Comparison

We evaluated six regression algorithms inside [Smart Phone Model.ipynb](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/Notebooks/Smart%20Phone%20Model.ipynb) using an 80/20 train/test split. Evaluation metrics include **Root Mean Squared Error (RMSE)**, **Mean Absolute Error (MAE)**, and the **Coefficient of Determination ($R^2$ Score)**.

### Model Performance on Log-Transformed Price Scale

| Model | RMSE | MAE | $R^2$ Score |
| :--- | :--- | :--- | :--- |
| **Random Forest Regressor** | **0.2482** | 0.1861 | **0.8980** |
| **Gradient Boosting Regressor** | 0.2539 | **0.1855** | 0.8933 |
| **Support Vector Regressor (SVR)** | 0.2834 | 0.2073 | 0.8671 |
| **Lasso Regression** | 0.3632 | 0.2783 | 0.7817 |
| **Ridge Regression** | 0.3636 | 0.2784 | 0.7813 |
| **Linear Regression (Baseline)** | 0.3636 | 0.2785 | 0.7813 |

### Model Performance on Original Price Scale (Actual Prices in INR)

When transforming predictions back to the original price scale ($e^y$), the performance shifts noticeably due to how different models handle variance in higher price ranges:

| Model | RMSE (₹) | MAE (₹) | $R^2$ Score |
| :--- | :--- | :--- | :--- |
| **Gradient Boosting Regressor** | **₹10,724.28** | **₹6,363.37** | **0.8799** |
| **Random Forest Regressor** | ₹12,278.56 | ₹6,874.12 | 0.8426 |
| **Support Vector Regressor (SVR)** | ₹13,436.27 | ₹7,415.31 | 0.8115 |
| **Linear Regression (Baseline)** | ₹20,124.40 | ₹10,862.35 | 0.5772 |
| **Ridge Regression** | ₹20,126.80 | ₹10,861.55 | 0.5771 |
| **Lasso Regression** | ₹20,129.65 | ₹10,856.01 | 0.5770 |

### 🏆 Final Model Selection
Although Random Forest achieved a slightly higher $R^2$ score on the log scale, **Gradient Boosting Regressor** significantly outperformed all other models on the **original price scale (INR)**. It achieved an $R^2$ score of **0.8799** and minimized the MAE to **₹6,363.37** (compared to Random Forest's MAE of ₹6,874.12). 

Consequently, the **Gradient Boosting Regressor** was chosen and exported as [gradient_boosting_regressor_model.joblib](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/gradient_boosting_regressor_model.joblib) for production deployment.

---

## 📂 Project Structure

```
Smartphone Price Prediction/
├── Datasets/
│   ├── smartphone_cleaned_v3.csv             # Cleaned data version 3
│   ├── smartphone_cleaned_v5.csv             # Cleaned data version 5
│   ├── smartphone_final.csv                  # Merged smartphone data
│   └── smartphones.xlsx                      # Original Excel datasheet
├── Notebooks/
│   ├── Data Cleaning Smartphone Data.ipynb    # Initial cleaning notebook
│   ├── Data Cleaning Round-2 Smartphone Data.ipynb # Fine-tuning cleaning notebook
│   ├── EDA on Smartphone Data.ipynb          # Exploratory analysis notebook
│   └── Smart Phone Model.ipynb               # Model training & comparison notebook
├── images/
│   └── Samsung S25.png                       # Screenshot of the S25 prediction
├── templates/
│   └── index.html                            # Frontend HTML template
├── app.py                                    # Flask web application backend
├── gradient_boosting_regressor_model.joblib  # Production-ready trained ML model
├── smartphone_final_model.csv                # Final dataset used for training
├── requirements.txt                          # Python dependencies list
└── README.md                                 # Documentation
```

---

## 💻 Web Program & Implementation

The application leverages a lightweight server client architecture:

1. **Flask Backend ([app.py](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/app.py))**:
   - Handles startup configuration and imports the trained model using `joblib`.
   - Exposes endpoint `GET /` to render the interactive form.
   - Exposes endpoint `POST /predict` which:
     - Extracts form data representing the 14 smartphone features.
     - Performs backend server-side validation ensuring inputs are present, positive numbers, and correct boundaries (e.g. binary checks for indicators).
     - Standardizes feature dimensions into a NumPy array matching the training columns.
     - Performs prediction and handles log-scale transformation inversion (`np.exp`).
     - Returns predictions to the UI or formats user-friendly error messages if validation fails.

2. **Frontend UI ([templates/index.html](file:///d:/ML%20Projects/Smartphone%20Price%20Prediction/templates/index.html))**:
   - Offers an intuitive, sectioned input form styled with modern CSS gradients, drop shadows, responsive layouts, and transitions.
   - Embeds client-side validation logic written in JavaScript to ensure input constraints are met before sending predictions.
   - Interactively disables/enables the submission button based on form validity, ensuring zero empty request payloads.

---

## ⚙️ Setup and Installation

### Prerequisites
- Python 3.8 or higher installed on your machine.
- Pip package manager.

### 1. Clone the Repository
```bash
git clone https://github.com/animus08/Smartphone-Price-Prediction.git
cd "Smartphone Price Prediction"
```

### 2. Environment Setup (Recommended)
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Web Server
```bash
python app.py
```
Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your web browser. Fill in the parameters (such as RAM, battery, cores) to predict the pricing details instantly!

---

## 👤 Author

**Developed by Anuj Modani**

Feel free to connect with me on [LinkedIn](https://www.linkedin.com/in/anuj-modani) or view my other projects on [GitHub](https://github.com/animus08).