from flask import Flask, request, jsonify, render_template, session
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import logging
from legal_knowledge import legal_knowledge_base, get_legal_response as fuzzy_legal_response
from database import save_chat, get_chat_history, get_questions_by_category

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for session

# Initialize NLTK components
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def get_legal_response(query):
    """Get response for legal query using fuzzy matching from legal_knowledge.py"""
    try:
        if not query or not isinstance(query, str):
            return {
                "response": "Please provide a valid legal question.",
                "category": "error",
                "follow_ups": []
            }

        # Use improved fuzzy matching from legal_knowledge.py
        response_text = fuzzy_legal_response(query)

        # Check if the response is a follow-up answer (not a category response)
        # We do this by checking if the response matches any follow-up answer in the knowledge base
        for category, data in legal_knowledge_base.items():
            for followup_q, followup_a in data.get('follow_ups', {}).items():
                if response_text == followup_a:
                    save_chat(query, response_text, category)
                    return {
                        "response": response_text,
                        "category": category,
                        "follow_ups": []
                    }

        # Determine category from response (simple heuristic)
        matched_category = None
        for category in legal_knowledge_base:
            if category.replace('_', ' ').lower() in response_text.lower():
                matched_category = category
                break

        # Add follow-up questions if a category matched
        follow_ups = []
        if matched_category:
            follow_ups = [q[0] for q in get_questions_by_category(matched_category)]
            if follow_ups:
                response_text += "\n\nWould you like to know more about any of these topics?"
                for i, question in enumerate(follow_ups, 1):
                    response_text += f"\n{i}. {question}"
            save_chat(query, response_text, matched_category)
            return {
                "response": response_text,
                "category": matched_category,
                "follow_ups": follow_ups
            }
        else:
            save_chat(query, response_text, "general")
            return {
                "response": response_text,
                "category": "general",
                "follow_ups": []
            }
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        error_response = "I'm having trouble processing your question. Please try again with a different wording."
        save_chat(query, error_response, "error")
        return {
            "response": error_response,
            "category": "error",
            "follow_ups": []
        }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({
                "response": "Please provide a message.",
                "category": "error",
                "follow_ups": []
            })
        
        query = data['message'].strip()
        response = get_legal_response(query)
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            "response": "I'm having trouble processing your request. Please try again.",
            "category": "error",
            "follow_ups": []
        })

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get chat history"""
    try:
        history = get_chat_history()
        return jsonify({
            "history": [
                {
                    "user_message": h[0],
                    "bot_response": h[1],
                    "category": h[2],
                    "timestamp": h[3]
                }
                for h in history
            ]
        })
    except Exception as e:
        logger.error(f"Error getting chat history: {str(e)}")
        return jsonify({
            "error": "Failed to retrieve chat history"
        }), 500

if __name__ == '__main__':
    app.run(debug=True) 