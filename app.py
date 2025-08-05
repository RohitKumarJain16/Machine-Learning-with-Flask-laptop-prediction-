from flask import Flask, render_template, request, url_for
import joblib
import numpy as np

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/project', methods=['POST', 'GET'])
def predict():
    if request.method == 'POST':
        brand = request.form['brand']
        processor_brand = request.form['processor_brand']
        number_of_ratings = request.form['number_of_ratings']
        number_of_reviews = request.form['number_of_reviews']

        try:
            X = np.array([[int(brand), int(processor_brand), int(number_of_ratings), int(number_of_reviews)]])
           
            prediction = "XX,XXX (Demo)" 
        except Exception as e:
            prediction = f"Invalid input: {e}"

       
        return render_template('project.html', predicted_price=prediction)

    return render_template('project.html', predicted_price=None)

if __name__ == "__main__":
    app.run(debug=True)
