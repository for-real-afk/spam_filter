from flask import Flask, render_template_string, request, jsonify
import re
from collections import Counter

app = Flask(__name__)

# Define keyword sets
SPAM_KEYWORDS = {
    'free', 'win', 'winner', 'cash', 'prize', 'money', 'urgent', 'act now',
    'limited time', 'offer', 'discount', 'guarantee', 'click here', 'buy now',
    'order now', 'credit', 'loan', 'debt', 'insurance', 'viagra', 'casino',
    'lottery', 'congratulations', 'selected', 'claim', 'bonus', 'money back',
    'risk free', 'no obligation', 'save money', 'double your', 'extra income'
}

HAM_KEYWORDS = {
    'meeting', 'project', 'thank you', 'thanks', 'attached', 'attachment',
    'schedule', 'deadline', 'report', 'update', 'team', 'discussion',
    'agenda', 'minutes', 'presentation', 'document', 'review', 'feedback',
    'proposal', 'contract', 'invoice', 'regarding', 'sincerely', 'best regards',
    'please', 'let me know', 'follow up', 'conference', 'collaborate'
}

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Email Spam Filter</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gradient-to-br from-gray-50 to-gray-100 min-h-screen py-8 px-4">
    <div class="max-w-4xl mx-auto">
        <!-- Header -->
        <div class="text-center mb-8">
            <h1 class="text-4xl font-bold text-gray-800 mb-2">📧 Email Spam Filter</h1>
            <p class="text-gray-600">Analyze your emails using keyword-based classification</p>
        </div>

        <!-- Main Card -->
        <div class="bg-white rounded-2xl shadow-xl p-8 mb-6">
            <form id="spamForm" class="space-y-6">
                <!-- Email Input -->
                <div>
                    <label for="emailBody" class="block text-sm font-semibold text-gray-700 mb-2">
                        Email Content
                    </label>
                    <textarea 
                        id="emailBody" 
                        name="email_body"
                        rows="12"
                        class="w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all resize-none"
                        placeholder="Paste your email content here to check if it's spam or not..."
                    ></textarea>
                </div>

                <!-- Analyze Button -->
                <button 
                    type="submit"
                    class="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold py-4 px-6 rounded-lg hover:from-blue-700 hover:to-purple-700 transform hover:scale-[1.02] transition-all shadow-lg"
                >
                    🔍 Analyze Email
                </button>
            </form>
        </div>

        <!-- Results Section -->
        <div id="results" class="hidden">
            <div id="resultCard" class="rounded-2xl shadow-xl p-8 transition-all">
                <div class="text-center mb-6">
                    <div id="resultIcon" class="text-6xl mb-4"></div>
                    <h2 id="resultTitle" class="text-3xl font-bold mb-2"></h2>
                    <p id="resultConfidence" class="text-lg font-semibold mb-4"></p>
                </div>

                <!-- Statistics -->
                <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                    <div class="bg-white bg-opacity-50 rounded-lg p-4 text-center">
                        <p class="text-sm font-medium text-gray-600 mb-1">Total Words</p>
                        <p id="totalWords" class="text-2xl font-bold"></p>
                    </div>
                    <div class="bg-white bg-opacity-50 rounded-lg p-4 text-center">
                        <p class="text-sm font-medium text-gray-600 mb-1">Spam Keywords</p>
                        <p id="spamCount" class="text-2xl font-bold"></p>
                    </div>
                    <div class="bg-white bg-opacity-50 rounded-lg p-4 text-center">
                        <p class="text-sm font-medium text-gray-600 mb-1">Ham Keywords</p>
                        <p id="hamCount" class="text-2xl font-bold"></p>
                    </div>
                </div>

                <!-- Keyword Lists -->
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div class="bg-white bg-opacity-50 rounded-lg p-4">
                        <h3 class="font-semibold text-gray-700 mb-2">Spam Keywords Found:</h3>
                        <div id="spamKeywords" class="flex flex-wrap gap-2"></div>
                    </div>
                    <div class="bg-white bg-opacity-50 rounded-lg p-4">
                        <h3 class="font-semibold text-gray-700 mb-2">Ham Keywords Found:</h3>
                        <div id="hamKeywords" class="flex flex-wrap gap-2"></div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Info Section -->
        <div class="mt-6 bg-white rounded-lg shadow-md p-6">
            <h3 class="font-semibold text-gray-800 mb-3">How it works:</h3>
            <ul class="space-y-2 text-sm text-gray-600">
                <li class="flex items-start">
                    <span class="mr-2">•</span>
                    <span>The filter analyzes keyword frequency in your email content</span>
                </li>
                <li class="flex items-start">
                    <span class="mr-2">•</span>
                    <span>Spam score is calculated based on the ratio of spam keywords to total words</span>
                </li>
                <li class="flex items-start">
                    <span class="mr-2">•</span>
                    <span>Confidence is determined by the strength of keyword signals</span>
                </li>
            </ul>
        </div>
    </div>

    <script>
        document.getElementById('spamForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const emailBody = document.getElementById('emailBody').value;
            
            if (!emailBody.trim()) {
                alert('Please enter some email content to analyze.');
                return;
            }

            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ email_body: emailBody })
                });

                const data = await response.json();
                displayResults(data);
            } catch (error) {
                alert('Error analyzing email. Please try again.');
                console.error(error);
            }
        });

        function displayResults(data) {
            const resultsDiv = document.getElementById('results');
            const resultCard = document.getElementById('resultCard');
            const isSpam = data.classification === 'Spam';

            // Show results
            resultsDiv.classList.remove('hidden');
            resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

            // Set colors and content based on classification
            if (isSpam) {
                resultCard.className = 'rounded-2xl shadow-xl p-8 transition-all bg-gradient-to-br from-red-50 to-red-100 border-2 border-red-300';
                document.getElementById('resultIcon').textContent = '⚠️';
                document.getElementById('resultTitle').textContent = 'SPAM DETECTED';
                document.getElementById('resultTitle').className = 'text-3xl font-bold mb-2 text-red-700';
                document.getElementById('resultConfidence').className = 'text-lg font-semibold mb-4 text-red-600';
            } else {
                resultCard.className = 'rounded-2xl shadow-xl p-8 transition-all bg-gradient-to-br from-blue-50 to-blue-100 border-2 border-blue-300';
                document.getElementById('resultIcon').textContent = '✅';
                document.getElementById('resultTitle').textContent = 'NOT SPAM';
                document.getElementById('resultTitle').className = 'text-3xl font-bold mb-2 text-blue-700';
                document.getElementById('resultConfidence').className = 'text-lg font-semibold mb-4 text-blue-600';
            }

            // Set confidence
            document.getElementById('resultConfidence').textContent = 
                `Confidence: ${(data.confidence * 100).toFixed(1)}%`;

            // Set statistics
            document.getElementById('totalWords').textContent = data.total_words;
            document.getElementById('spamCount').textContent = data.spam_keyword_count;
            document.getElementById('hamCount').textContent = data.ham_keyword_count;

            // Display keywords
            const spamKeywordsDiv = document.getElementById('spamKeywords');
            spamKeywordsDiv.innerHTML = data.spam_keywords_found.length > 0
                ? data.spam_keywords_found.map(kw => 
                    `<span class="px-2 py-1 bg-red-200 text-red-800 rounded text-xs font-medium">${kw}</span>`
                  ).join('')
                : '<span class="text-gray-500 text-sm">None found</span>';

            const hamKeywordsDiv = document.getElementById('hamKeywords');
            hamKeywordsDiv.innerHTML = data.ham_keywords_found.length > 0
                ? data.ham_keywords_found.map(kw => 
                    `<span class="px-2 py-1 bg-blue-200 text-blue-800 rounded text-xs font-medium">${kw}</span>`
                  ).join('')
                : '<span class="text-gray-500 text-sm">None found</span>';
        }
    </script>
</body>
</html>
'''

def classify_email(email_body):
    """
    Classify email as spam or ham using keyword frequency analysis.
    """
    # Normalize text
    text = email_body.lower()
    
    # Remove special characters and split into words
    words = re.findall(r'\b\w+\b', text)
    total_words = len(words)
    
    if total_words == 0:
        return {
            'classification': 'Not Spam',
            'confidence': 0.5,
            'spam_score': 0,
            'spam_keyword_count': 0,
            'ham_keyword_count': 0,
            'total_words': 0,
            'spam_keywords_found': [],
            'ham_keywords_found': []
        }
    
    # Find spam keywords
    spam_keywords_found = []
    spam_count = 0
    for keyword in SPAM_KEYWORDS:
        if keyword in text:
            spam_keywords_found.append(keyword)
            # Count occurrences
            spam_count += text.count(keyword)
    
    # Find ham keywords
    ham_keywords_found = []
    ham_count = 0
    for keyword in HAM_KEYWORDS:
        if keyword in text:
            ham_keywords_found.append(keyword)
            # Count occurrences
            ham_count += text.count(keyword)
    
    # Calculate spam score (ratio of spam keywords to total words)
    spam_score = spam_count / total_words if total_words > 0 else 0
    
    # Adjust score based on ham keywords (reduce spam likelihood)
    ham_factor = ham_count / total_words if total_words > 0 else 0
    adjusted_score = spam_score - (ham_factor * 0.5)
    
    # Classification threshold
    threshold = 0.05
    is_spam = adjusted_score > threshold
    
    # Calculate confidence based on keyword strength
    if is_spam:
        confidence = min(0.95, 0.5 + adjusted_score * 5)
    else:
        confidence = min(0.95, 0.5 + ham_factor * 3)
        if spam_count == 0:
            confidence = max(confidence, 0.7)
    
    return {
        'classification': 'Spam' if is_spam else 'Not Spam',
        'confidence': confidence,
        'spam_score': spam_score,
        'spam_keyword_count': spam_count,
        'ham_keyword_count': ham_count,
        'total_words': total_words,
        'spam_keywords_found': spam_keywords_found[:10],  # Limit to first 10
        'ham_keywords_found': ham_keywords_found[:10]     # Limit to first 10
    }

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    email_body = data.get('email_body', '')
    
    result = classify_email(email_body)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)