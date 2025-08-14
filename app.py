from flask import Flask, render_template, request, redirect, url_for, jsonify, session, flash
import datetime
import json
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'smart_finance_secret_key_2025'  # Change this in production

# Sample data for the application
sample_budget_data = {
    'total_income': 75000,
    'total_expenses': 45000,
    'savings': 30000,
    'categories': {
        'Food & Dining': 15000,
        'Transportation': 8000,
        'Entertainment': 5000,
        'Shopping': 12000,
        'Utilities': 5000
    },
    'monthly_data': [
        {'month': 'Jan', 'income': 75000, 'expense': 45000},
        {'month': 'Feb', 'income': 78000, 'expense': 47000},
        {'month': 'Mar', 'income': 75000, 'expense': 43000},
        {'month': 'Apr', 'income': 80000, 'expense': 48000},
        {'month': 'May', 'income': 75000, 'expense': 45000},
        {'month': 'Jun', 'income': 77000, 'expense': 46000}
    ]
}

sample_habits = [
    {'id': 1, 'name': 'Track Daily Expenses', 'streak': 15, 'target': 30, 'completed_today': True},
    {'id': 2, 'name': 'Review Budget Weekly', 'streak': 8, 'target': 12, 'completed_today': False},
    {'id': 3, 'name': 'Save 20% of Income', 'streak': 22, 'target': 30, 'completed_today': True},
    {'id': 4, 'name': 'Avoid Impulse Buying', 'streak': 5, 'target': 21, 'completed_today': False}
]

sample_transactions = [
    {'date': '2025-08-14', 'description': 'Grocery Store', 'amount': -2500, 'category': 'Food'},
    {'date': '2025-08-13', 'description': 'Salary Credit', 'amount': 75000, 'category': 'Income'},
    {'date': '2025-08-13', 'description': 'Netflix Subscription', 'amount': -199, 'category': 'Entertainment'},
    {'date': '2025-08-12', 'description': 'Uber Ride', 'amount': -350, 'category': 'Transportation'},
    {'date': '2025-08-12', 'description': 'Coffee Shop', 'amount': -150, 'category': 'Food'}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/budget-summary')
def budget_summary():
    return render_template('budget_summary.html', budget_data=sample_budget_data)

@app.route('/spending-insights')
def spending_insights():
    return render_template('spending_insights.html', 
                         budget_data=sample_budget_data, 
                         transactions=sample_transactions)

@app.route('/spending-calendar')
def spending_calendar():
    return render_template('spending_calendar.html', transactions=sample_transactions)

@app.route('/track-habits')
def track_habits():
    habits = session.get('habits', sample_habits)
    return render_template('track_habits.html', habits=habits)

@app.route('/digital-jar')
def digital_jar():
    jars = session.get('jars', [
        {'id': 1, 'name': 'Emergency Fund', 'target': 100000, 'current': 25000, 'created': '2025-01-01'},
        {'id': 2, 'name': 'Vacation Fund', 'target': 50000, 'current': 15000, 'created': '2025-02-01'},
        {'id': 3, 'name': 'New Gadget', 'target': 30000, 'current': 8000, 'created': '2025-03-01'}
    ])
    return render_template('digital_jar.html', jars=jars)

@app.route('/ai-qa')
def ai_qa():
    return render_template('ai_qa.html')

@app.route('/nlu-analysis')
def nlu_analysis():
    return render_template('nlu_analysis.html')

@app.route('/create-account')
def create_account():
    return render_template('create_account.html')

# API Routes for form handling and AJAX requests

@app.route('/api/create-jar', methods=['POST'])
def create_jar():
    try:
        data = request.get_json()
        jars = session.get('jars', [])
        new_jar = {
            'id': len(jars) + 1,
            'name': data.get('name'),
            'target': float(data.get('target', 0)),
            'current': 0,
            'created': datetime.datetime.now().strftime('%Y-%m-%d')
        }
        jars.append(new_jar)
        session['jars'] = jars
        return jsonify({'success': True, 'jar': new_jar})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-money', methods=['POST'])
def add_money():
    try:
        data = request.get_json()
        jar_id = int(data.get('jar_id'))
        amount = float(data.get('amount', 0))

        jars = session.get('jars', [])
        for jar in jars:
            if jar['id'] == jar_id:
                jar['current'] += amount
                break

        session['jars'] = jars
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/ask-ai', methods=['POST'])
def ask_ai():
    try:
        data = request.get_json()
        question = data.get('question', '').lower()

        # Simple AI responses based on keywords
        responses = {
            'budget': 'Based on your current spending pattern, I recommend following the 50/30/20 rule: 50% for needs, 30% for wants, and 20% for savings and debt repayment.',
            'save': 'Here are some effective saving tips: 1) Set up automatic transfers to savings, 2) Track all expenses for a month, 3) Use the 24-hour rule for non-essential purchases, 4) Find cheaper alternatives for regular expenses.',
            'invest': 'For beginners, consider: 1) Start with SIP in diversified mutual funds, 2) Build an emergency fund first, 3) Understand your risk tolerance, 4) Don\'t put all money in one investment.',
            'debt': 'To manage debt effectively: 1) List all debts and interest rates, 2) Pay minimum on all, extra on highest interest debt, 3) Consider debt consolidation if beneficial, 4) Avoid taking new debt while paying off existing ones.',
            'expense': 'To reduce expenses: 1) Review monthly subscriptions, 2) Cook more meals at home, 3) Use public transport when possible, 4) Compare prices before major purchases.',
            'income': 'To increase income: 1) Develop new skills for promotion, 2) Consider freelance work, 3) Start a side business, 4) Invest in dividend-paying stocks or rental property.',
            'tax': 'For tax savings: 1) Maximize contributions to 401k/EPF, 2) Invest in tax-saving mutual funds, 3) Keep all investment receipts, 4) Consider tax-saving insurance policies.'
        }

        response = "I'm here to help with your financial questions! I can provide advice on budgeting, saving, investing, debt management, and more. Could you please be more specific about what you'd like to know?"

        for keyword, answer in responses.items():
            if keyword in question:
                response = answer
                break

        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': 'Sorry, I encountered an error. Please try again.'})

@app.route('/api/toggle-habit', methods=['POST'])
def toggle_habit():
    try:
        data = request.get_json()
        habit_id = int(data.get('habit_id'))

        habits = session.get('habits', sample_habits)
        for habit in habits:
            if habit['id'] == habit_id:
                habit['completed_today'] = not habit.get('completed_today', False)
                if habit['completed_today']:
                    habit['streak'] += 1
                break

        session['habits'] = habits
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-habit', methods=['POST'])
def add_habit():
    try:
        data = request.get_json()
        habits = session.get('habits', sample_habits)

        new_habit = {
            'id': max([h['id'] for h in habits]) + 1 if habits else 1,
            'name': data.get('name'),
            'target': int(data.get('target', 30)),
            'streak': 0,
            'completed_today': False
        }

        habits.append(new_habit)
        session['habits'] = habits
        return jsonify({'success': True, 'habit': new_habit})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/analyze-text', methods=['POST'])
def analyze_text():
    try:
        data = request.get_json()
        text = data.get('text', '')

        # Simple NLU analysis - in real app, you'd use actual NLP libraries
        analysis = {
            'language': 'English',
            'sentiment': 'Neutral',
            'entities': [],
            'keywords': [],
            'summary': f'Analyzed text with {len(text.split())} words.'
        }

        # Basic keyword extraction
        financial_keywords = ['money', 'budget', 'income', 'expense', 'save', 'invest', 'debt', 'loan', 'bank', 'credit']
        found_keywords = [word for word in financial_keywords if word.lower() in text.lower()]
        analysis['keywords'] = found_keywords

        # Simple sentiment analysis
        positive_words = ['good', 'great', 'excellent', 'profitable', 'gain', 'increase']
        negative_words = ['bad', 'poor', 'loss', 'debt', 'decrease', 'problem']

        positive_count = sum(1 for word in positive_words if word in text.lower())
        negative_count = sum(1 for word in negative_words if word in text.lower())

        if positive_count > negative_count:
            analysis['sentiment'] = 'Positive'
        elif negative_count > positive_count:
            analysis['sentiment'] = 'Negative'

        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/submit-account', methods=['POST'])
def submit_account():
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')

        # In a real app, you would save this to a database
        session['user'] = {
            'name': name, 
            'email': email, 
            'phone': phone,
            'created_at': datetime.datetime.now().isoformat()
        }

        flash('Account created successfully!', 'success')
        return redirect(url_for('index'))
    except Exception as e:
        flash('Error creating account. Please try again.', 'error')
        return redirect(url_for('create_account'))

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
