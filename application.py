from math import e
from flask import Flask, request, jsonify,render_template
from src.logger import logging
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from src.pipeline.predict_pipeline import CustomData,PredictPipeline


application = Flask(__name__)
app = application
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predictdata',methods=['GET','POST'])
def predict_datapoint():
    if request.method == 'GET':
        return render_template('home.html')
    else:
        try:
            data = CustomData(
                gender=request.form.get('gender'),
                race_ethnicity=request.form.get('race_ethnicity'),
                parental_level_of_education=request.form.get('parental_level_of_education'),
                lunch=request.form.get('lunch'),
                test_preparation_course=request.form.get('test_preparation_course'),
                writing_score=float(request.form.get('writing_score')),
                reading_score=float(request.form.get('reading_score'))
            )
            pred_df = data.get_data_as_dataframe()
            print("Input DataFrame:")
            print(pred_df)
            pred_pipeline = PredictPipeline()
            results = pred_pipeline.predict(pred_df)
            print("Prediction results:", results)
            print("Results type:", type(results))
            if results is not None and len(results) > 0:
                # Convert numpy array/scalar to Python float
                result_value = float(results[0]) if hasattr(results, '__len__') else float(results)
                print("Result value:", result_value)
                return render_template('home.html', results=result_value)
            else:
                return render_template('home.html', error="Prediction returned empty result")
        except Exception as e:
            logging.error(f"Error in prediction: {str(e)}", exc_info=True)
            return render_template('home.html', error=f"Error: {str(e)}")


if __name__ == "__main__":
    app.run(host="0.0.0.0")