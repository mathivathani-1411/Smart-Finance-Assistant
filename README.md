# Smart Finance Assistant - Flask Web Application

A comprehensive personal finance management web application built with Flask, featuring budget tracking, spending insights, habit tracking, and AI-powered financial assistance.

## Features

- 📊 **Budget Summary**: Track income, expenses, and savings with visual charts
- 💡 **Spending Insights**: Analyze spending patterns and get optimization suggestions  
- 📅 **Spending Calendar**: View transactions in a calendar format
- 🎯 **Habit Tracker**: Build and maintain good financial habits
- 💰 **Digital Jar**: Create saving goals and track progress
- 🤖 **AI Q&A**: Get personalized financial advice from AI assistant
- 🧠 **NLU Analysis**: Natural language understanding for financial texts
- 👤 **Account Management**: User registration and profile management

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation & Setup

1. **Extract the project files**
   ```bash
   unzip smart_finance_flask_app.zip
   cd smart_finance_flask_app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   Open your web browser and navigate to: `http://localhost:5000`

## Project Structure

```
smart_finance_flask_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   ├── budget_summary.html
│   ├── spending_insights.html
│   ├── spending_calendar.html
│   ├── track_habits.html
│   ├── digital_jar.html
│   ├── ai_qa.html
│   ├── nlu_analysis.html
│   └── create_account.html
└── static/              # Static files
    ├── css/
    │   └── style.css    # Common styles
    ├── js/
    │   └── main.js      # JavaScript functionality
    └── images/          # Image assets (empty)
```

## Usage

### Navigation
- **Home Page**: Overview of all features and navigation
- **Budget Summary**: View income, expenses, and savings breakdown
- **Spending Insights**: Analyze spending patterns with charts
- **Spending Calendar**: Calendar view of all transactions
- **Track Habits**: Build and monitor financial habits
- **Digital Jar**: Set and track saving goals
- **AI Q&A**: Ask financial questions and get AI responses
- **NLU Analysis**: Analyze financial text content
- **Create Account**: User registration form

### API Endpoints
The application includes several API endpoints for dynamic functionality:
- `POST /api/create-jar` - Create new saving jars
- `POST /api/add-money` - Add money to jars
- `POST /api/ask-ai` - Get AI financial advice
- `POST /api/toggle-habit` - Toggle habit completion
- `POST /api/add-habit` - Add new habits
- `POST /api/analyze-text` - Analyze text with NLU
- `POST /api/submit-account` - Create user account

## Development

### Adding New Features
1. Add new routes in `app.py`
2. Create corresponding HTML templates in `templates/`
3. Add any required CSS in `static/css/style.css`
4. Add JavaScript functionality in `static/js/main.js`

### Database Integration
Currently uses session storage for demo purposes. For production:
1. Install database packages (SQLAlchemy, etc.)
2. Create database models
3. Replace session storage with database operations

### Security Considerations
- Change the secret key in `app.py` for production
- Implement proper user authentication
- Add input validation and sanitization
- Use HTTPS in production

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Kill process using port 5000
   sudo lsof -t -i tcp:5000 | xargs kill
   ```

2. **Module not found errors**
   ```bash
   # Ensure you're in the correct directory and dependencies are installed
   pip install -r requirements.txt
   ```

3. **Permission denied errors**
   ```bash
   # On Windows, run CMD as administrator
   # On Mac/Linux, check file permissions
   chmod +x app.py
   ```

## License

This project is created for educational and demonstration purposes.

## Support

For issues and questions, please check the code comments and Flask documentation.
