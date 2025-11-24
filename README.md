# 📧 Email Spam Filter

A simple yet effective email spam filter built with Flask that uses keyword-based classification to detect spam emails. This project simulates a Naive Bayes approach using predefined spam and ham (legitimate) keyword sets.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

- **Keyword-Based Classification**: Uses 30+ spam keywords and 28+ ham keywords
- **Smart Scoring Algorithm**: Calculates spam probability based on keyword frequency ratios
- **Confidence Scoring**: Provides confidence levels (50-95%) for each classification
- **Modern UI**: Clean, responsive interface built with Tailwind CSS
- **Visual Feedback**: 
  - Bright red theme for spam detection
  - Soft blue theme for legitimate emails
- **Detailed Analysis**: Shows word counts, detected keywords, and statistics

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/for-real-afk/spam_filter.git
cd email-spam-filter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python spam_filter.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 📖 How It Works

### Classification Algorithm

1. **Text Normalization**: Converts email text to lowercase and extracts words
2. **Keyword Matching**: Searches for predefined spam and ham keywords
3. **Score Calculation**: 
   - Spam Score = (Spam keyword occurrences) / (Total words)
   - Adjusted Score = Spam Score - (Ham Score × 0.5)
4. **Classification**: If adjusted score > 5%, email is classified as spam
5. **Confidence**: Calculated based on keyword signal strength

### Keyword Sets

**Spam Keywords** (30+):
- free, win, winner, cash, prize, money
- urgent, act now, limited time, click here
- guarantee, credit, loan, debt, casino
- And more...

**Ham Keywords** (28+):
- meeting, project, thank you, attached
- schedule, deadline, report, update, team
- agenda, presentation, review, feedback
- And more...

## 💡 Usage Examples

### Spam Email Example
```
Subject: CONGRATULATIONS!!!

You've WON a FREE cash prize of $1,000,000! 
Click here NOW to claim your money. This is a 
limited time offer - act now! Risk free, no 
obligation. Guaranteed winner!
```

**Result**: ⚠️ SPAM DETECTED (High Confidence)

### Legitimate Email Example
```
Subject: Project Update

Hi Team,

Thank you for the meeting yesterday. Attached 
is the project report for your review. Please 
provide feedback by the deadline. Let's schedule 
a follow-up discussion next week.

Best regards
```

**Result**: ✅ NOT SPAM (High Confidence)

## 🎨 UI Features

- **Large Text Area**: Easy input of email content
- **Real-time Analysis**: Instant classification on submission
- **Color-Coded Results**:
  - 🔴 Red gradient for spam (red-50 to red-100)
  - 🔵 Blue gradient for legitimate emails (blue-50 to blue-100)
- **Statistics Dashboard**: Word counts and keyword statistics
- **Keyword Badges**: Visual display of detected keywords
- **Responsive Design**: Works on desktop and mobile devices

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, JavaScript (Vanilla)
- **Styling**: Tailwind CSS (CDN)
- **Classification**: Custom keyword-based algorithm

## 📁 Project Structure

```
email-spam-filter/
├── spam_filter.py          # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
└── .gitignore            # Git ignore file
```

## ⚙️ Configuration

You can customize the keyword sets in `spam_filter.py`:

```python
SPAM_KEYWORDS = {
    'free', 'win', 'cash', 'prize', 'urgent',
    # Add your own spam keywords here
}

HAM_KEYWORDS = {
    'meeting', 'project', 'thank you', 'attached',
    # Add your own ham keywords here
}
```

You can also adjust the classification threshold:

```python
threshold = 0.05  # 5% spam keyword ratio
```

## 🔍 API Endpoints

### `GET /`
Returns the main HTML interface

### `POST /analyze`
Analyzes email content and returns classification results

**Request Body**:
```json
{
  "email_body": "Your email content here"
}
```

**Response**:
```json
{
  "classification": "Spam",
  "confidence": 0.87,
  "spam_score": 0.12,
  "spam_keyword_count": 5,
  "ham_keyword_count": 1,
  "total_words": 42,
  "spam_keywords_found": ["free", "win", "cash"],
  "ham_keywords_found": ["thank"]
}
```

## 🚧 Limitations

- **Keyword-based approach**: May not catch sophisticated spam
- **No learning capability**: Uses fixed keyword sets
- **Language**: Currently supports English only
- **Context-insensitive**: Doesn't understand sentence context

## 🔮 Future Enhancements

- [ ] Machine learning model integration (Naive Bayes, SVM)
- [ ] Training capability with user feedback
- [ ] Multi-language support
- [ ] Email header analysis
- [ ] URL and link analysis
- [ ] Pattern recognition for common spam formats
- [ ] Whitelist/blacklist functionality
- [ ] Batch email processing

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

Your Name
- GitHub: [[@yourusername](https://github.com/for-real-afk)]

## 🙏 Acknowledgments

- Built as a learning project for binary classification
- Inspired by classic Naive Bayes spam filters
- UI design powered by Tailwind CSS

## 📞 Support

If you encounter any issues or have questions, please [open an issue](https://github.com/for-real-afk/spam_filter.git) on GitHub.

---

**Note**: This is a demonstration project for educational purposes. For production use, consider implementing more sophisticated machine learning algorithms and security measures.