from flask import Flask, render_template, jsonify
import json
import random
from datetime import datetime, timedelta

app = Flask(__name__)

# Fixed portfolio data for impressive visualizations
def get_portfolio_data():
    # Fixed sales data showing growth trend over 30 days
    sales_data = [
        {'date': '2024-01-01', 'sales': 12500, 'orders': 45, 'customers': 180},
        {'date': '2024-01-02', 'sales': 13200, 'orders': 52, 'customers': 195},
        {'date': '2024-01-03', 'sales': 11800, 'orders': 38, 'customers': 165},
        {'date': '2024-01-04', 'sales': 14100, 'orders': 61, 'customers': 210},
        {'date': '2024-01-05', 'sales': 15200, 'orders': 58, 'customers': 225},
        {'date': '2024-01-06', 'sales': 13800, 'orders': 49, 'customers': 198},
        {'date': '2024-01-07', 'sales': 16500, 'orders': 67, 'customers': 245},
        {'date': '2024-01-08', 'sales': 14200, 'orders': 55, 'customers': 208},
        {'date': '2024-01-09', 'sales': 15800, 'orders': 63, 'customers': 235},
        {'date': '2024-01-10', 'sales': 17100, 'orders': 72, 'customers': 258},
        {'date': '2024-01-11', 'sales': 14900, 'orders': 59, 'customers': 220},
        {'date': '2024-01-12', 'sales': 18300, 'orders': 78, 'customers': 275},
        {'date': '2024-01-13', 'sales': 16200, 'orders': 65, 'customers': 240},
        {'date': '2024-01-14', 'sales': 18900, 'orders': 84, 'customers': 290},
        {'date': '2024-01-15', 'sales': 17600, 'orders': 71, 'customers': 265},
        {'date': '2024-01-16', 'sales': 19400, 'orders': 89, 'customers': 305},
        {'date': '2024-01-17', 'sales': 16800, 'orders': 69, 'customers': 250},
        {'date': '2024-01-18', 'sales': 21200, 'orders': 95, 'customers': 320},
        {'date': '2024-01-19', 'sales': 18700, 'orders': 82, 'customers': 295},
        {'date': '2024-01-20', 'sales': 22300, 'orders': 98, 'customers': 335},
        {'date': '2024-01-21', 'sales': 19800, 'orders': 87, 'customers': 310},
        {'date': '2024-01-22', 'sales': 23500, 'orders': 104, 'customers': 350},
        {'date': '2024-01-23', 'sales': 20900, 'orders': 91, 'customers': 325},
        {'date': '2024-01-24', 'sales': 24800, 'orders': 112, 'customers': 370},
        {'date': '2024-01-25', 'sales': 22100, 'orders': 96, 'customers': 340},
        {'date': '2024-01-26', 'sales': 26400, 'orders': 118, 'customers': 385},
        {'date': '2024-01-27', 'sales': 23700, 'orders': 105, 'customers': 360},
        {'date': '2024-01-28', 'sales': 27900, 'orders': 125, 'customers': 405},
        {'date': '2024-01-29', 'sales': 25200, 'orders': 109, 'customers': 375},
        {'date': '2024-01-30', 'sales': 29800, 'orders': 134, 'customers': 425}
    ]

    # Fixed category data showing realistic market distribution
    category_data = [
        {'category': 'Technology', 'value': 125000, 'percentage': 35.2},
        {'category': 'Healthcare', 'value': 89000, 'percentage': 25.1},
        {'category': 'Finance', 'value': 67000, 'percentage': 18.9},
        {'category': 'Education', 'value': 45000, 'percentage': 12.7},
        {'category': 'E-commerce', 'value': 29000, 'percentage': 8.1}
    ]

    # Fixed monthly revenue data showing growth and profitability
    revenue_data = [
        {'month': 'Jan', 'revenue': 125000, 'profit': 35000},
        {'month': 'Feb', 'revenue': 138000, 'profit': 41000},
        {'month': 'Mar', 'revenue': 152000, 'profit': 48000},
        {'month': 'Apr', 'revenue': 169000, 'profit': 55000},
        {'month': 'May', 'revenue': 185000, 'profit': 62000},
        {'month': 'Jun', 'revenue': 201000, 'profit': 71000},
        {'month': 'Jul', 'revenue': 178000, 'profit': 59000},
        {'month': 'Aug', 'revenue': 195000, 'profit': 68000},
        {'month': 'Sep', 'revenue': 214000, 'profit': 78000},
        {'month': 'Oct', 'revenue': 238000, 'profit': 89000},
        {'month': 'Nov', 'revenue': 265000, 'profit': 102000},
        {'month': 'Dec', 'revenue': 289000, 'profit': 115000}
    ]

    return {
        'sales': sales_data,
        'categories': category_data,
        'revenue': revenue_data
    }

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/data')
def get_data():
    return jsonify(get_portfolio_data())

@app.route('/api/sales')
def get_sales():
    return jsonify(get_portfolio_data()['sales'])

@app.route('/api/categories')
def get_categories():
    return jsonify(get_portfolio_data()['categories'])

@app.route('/api/revenue')
def get_revenue():
    return jsonify(get_portfolio_data()['revenue'])

if __name__ == '__main__':
    app.run(debug=True)