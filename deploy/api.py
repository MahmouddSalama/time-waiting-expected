from flask import Flask, request, jsonify
import joblib
import pandas as pd

model = joblib.load('waiting_time_model.pkl')

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        input_data = {
            'Queue_Length': float(request.form['Queue_Length']),
            'Reservation_Count': float(request.form['Reservation_Count']),
            'Available_Tables': float(request.form['Available_Tables']),
            'Avg_Serving_Time': float(request.form['Avg_Serving_Time']),
            'Group_Size': float(request.form['Group_Size']),
            'Peak_Hour': float(request.form['Peak_Hour']),
            'Weather': request.form['Weather'],
            'Employee_Count': float(request.form['Employee_Count']),
            'Event_Nearby': float(request.form['Event_Nearby']),
            'Holiday': float(request.form['Holiday']),
            'Historical_Queue_Avg': float(request.form['Historical_Queue_Avg']),
            'Customer_Ratings': float(request.form['Customer_Ratings']),
            'Location_Type': request.form['Location_Type'],
            'AM_PM': request.form['AM_PM']
        }

        input_df = pd.DataFrame([input_data])

        prediction = model.predict(input_df)

        return jsonify({'predicted_waiting_time': prediction[0]})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)