# Import Flask components for routing and rendering templates
from flask import Flask, render_template, request

# Import pandas for data handling and Plotly for charting
import pandas as pd
import plotly.express as px
import plotly.io as pio

# Initialize the Flask app
app = Flask(__name__)

# Load the CSV data into a DataFrame
df = pd.read_csv('data.csv')

# Convert 'Date' column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Normalize category names to Title Case for consistent filtering
df['Category'] = df['Category'].str.title()

# Home route: shows the filter form


@app.route('/')
def index():
    # Get unique categories for dropdown
    categories = sorted(df['Category'].unique())
    return render_template('data.html', categories=categories)

# Dashboard route: handles form submission and displays chart


@app.route('/dashboard', methods=['POST'])
def dashboard():
    # Get form inputs and normalize category
    selected_category = request.form['category'].title()
    start_date = pd.to_datetime(request.form['start_date'])
    end_date = pd.to_datetime(request.form['end_date'])

    # Filter the data based on inputs
    filtered = df[
        (df['Category'] == selected_category) &
        (df['Date'] >= start_date) &
        (df['Date'] <= end_date)
    ]

    # Debug output to verify filtering
    print("Selected Category:", selected_category)
    print("Date Range:", start_date, "to", end_date)
    print("Filtered Rows:", len(filtered))

    # If no data found, show message
    if filtered.empty:
        return render_template('dashboard1.html', chart=None)

    # Create Plotly line chart
    fig = px.line(filtered, x='Date', y='Amount',
                  title=f'{selected_category} Spending Over Time')

    # Convert chart to HTML for embedding
    chart_html = pio.to_html(fig, full_html=False)

    # Render dashboard with chart
    return render_template('dashboard1.html', chart=chart_html)


# Run the app in debug mode
if __name__ == '__main__':
    app.run(debug=True)
