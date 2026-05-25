from flask import Flask, render_template, request, flash
import pandas as pd

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'replace-with-secure-key'

ALLOWED_EXTENSIONS = {'csv'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def build_summary(df):
    summary = {
        'total_transactions': int(len(df)),
        'columns': df.columns.tolist(),
        'avg_rating': None,
        'average_quantity': None,
        'top_line': None,
        'total_sales': 0.0,
        'product_line_labels': [],
        'product_line_values': [],
        'city_labels': [],
        'city_values': [],
        'monthly_labels': [],
        'monthly_values': [],
        'payment_labels': [],
        'payment_values': [],
    }

    if 'Total' in df.columns:
        summary['total_sales'] = round(float(df['Total'].sum()), 2)
    else:
        summary['total_sales'] = round(float(df.select_dtypes(include='number').sum().sum()), 2)

    if 'Rating' in df.columns:
        summary['avg_rating'] = round(float(df['Rating'].mean()), 2)

    if 'Quantity' in df.columns:
        summary['average_quantity'] = round(float(df['Quantity'].mean()), 2)

    if {'Product line', 'Total'}.issubset(df.columns):
        line_totals = df.groupby('Product line')['Total'].sum().sort_values(ascending=False)
        summary['top_line'] = line_totals.index[0]
        summary['product_line_labels'] = line_totals.index.tolist()
        summary['product_line_values'] = [round(float(v), 2) for v in line_totals.values]

    if {'City', 'Total'}.issubset(df.columns):
        city_totals = df.groupby('City')['Total'].sum().sort_values(ascending=False)
        summary['city_labels'] = city_totals.index.tolist()
        summary['city_values'] = [round(float(v), 2) for v in city_totals.values]

    if {'Date', 'Total'}.issubset(df.columns):
        df = df.copy()
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        monthly_totals = df.dropna(subset=['Date']).groupby(df['Date'].dt.to_period('M'))['Total'].sum().sort_index()
        summary['monthly_labels'] = [str(label) for label in monthly_totals.index]
        summary['monthly_values'] = [round(float(v), 2) for v in monthly_totals.values]

    if 'Payment' in df.columns:
        payment_counts = df['Payment'].value_counts()
        summary['payment_labels'] = payment_counts.index.tolist()
        summary['payment_values'] = [int(v) for v in payment_counts.values]

    return summary


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        uploaded_file = request.files.get('file')
        if uploaded_file is None or uploaded_file.filename == '':
            flash('Please select a CSV file to upload.')
            return render_template('index.html')

        if not allowed_file(uploaded_file.filename):
            flash('Only CSV files are supported. Please upload a .csv file.')
            return render_template('index.html')

        try:
            dataset = pd.read_csv(uploaded_file)
        except Exception as exc:
            flash(f'Unable to read the CSV file. Please check the file format. ({exc})')
            return render_template('index.html')

        summary = build_summary(dataset)
        return render_template('results.html', summary=summary)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
