from flask import Flask, render_template, request, session
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
app.secret_key = 'smartphone_price_predictor_secret_key_2024'

# Load the model
model = joblib.load('gradient_boosting_regressor_model.joblib')

# Load the CSV to get feature names (optional, but good for validation)
df = pd.read_csv('smartphone_final_model.csv')

# Features used for prediction (excluding price and price_log)
features = ['num_cores', 'processor_speed', 'battery_capacity', 'fast_charging_available', 'fast_charging',
            'ram_capacity', 'internal_memory', 'screen_size', 'refresh_rate', 'num_rear_cameras',
            'primary_camera_rear', 'primary_camera_front', 'extended_memory_available', 'extended_upto']

@app.route('/')
def home():
    session.pop('prediction', None)
    session.pop('error', None)
    return render_template('index.html', form_data=session.get('form_data', {}))

@app.route('/predict', methods=['POST'])
def predict():
    form_data = {feature: request.form.get(feature, '') for feature in features}
    session['form_data'] = form_data
    try:
        # Validate inputs
        errors = []
        for feature in features:
            value = request.form.get(feature, '').strip()
            if not value:
                errors.append(f"{feature.replace('_', ' ').title()} is required")
                continue
            try:
                num_value = float(value)
                if feature in ['fast_charging_available', 'extended_memory_available']:
                    if num_value not in [0, 1]:
                        errors.append(f"{feature.replace('_', ' ').title()} must be 0 or 1")
                elif num_value < 0:
                    errors.append(f"{feature.replace('_', ' ').title()} must be positive")
            except ValueError:
                errors.append(f"{feature.replace('_', ' ').title()} must be a valid number")
        
        if errors:
            error_msg = "; ".join(errors)
            session['error'] = error_msg
            session.pop('prediction', None)
            return render_template('index.html', error=session['error'], form_data=form_data, has_error=True)
        
        # Get form data
        input_data = []
        for feature in features:
            value = float(request.form[feature])
            input_data.append(value)

        # Convert to numpy array and reshape
        input_array = np.array(input_data).reshape(1, -1)

        # Make prediction (model predicts log price, so exponentiate to get actual price)
        predicted_log_price = model.predict(input_array)[0]
        predicted_price = np.exp(predicted_log_price)

        session['prediction'] = round(predicted_price, 2)
        session.pop('error', None)
        return render_template('index.html', prediction=session['prediction'], form_data=form_data)
    except Exception as e:
        session['error'] = str(e)
        session.pop('prediction', None)
        return render_template('index.html', error=session['error'], form_data=form_data, has_error=True)

if __name__ == '__main__':
    app.run(debug=True)