# Legal Advice Chatbot

A sophisticated chatbot that provides basic legal information and guidance using Natural Language Processing (NLP) to understand and respond to legal queries.

## Features

- **Natural Language Understanding**: Uses advanced NLP techniques to comprehend legal queries
- **Multiple Legal Categories**: Covers various areas of law including:
  - Criminal Law
  - Contract Law
  - Property Law
  - Family Law
  - General Legal Information
- **Intelligent Response System**: Provides relevant and accurate legal information
- **User-Friendly Interface**: Clean and intuitive chat interface
- **Error Handling**: Robust error handling and user feedback

## Technical Stack

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, Tailwind CSS
- **NLP**: NLTK, spaCy
- **Machine Learning**: scikit-learn
- **API**: RESTful API design

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/legal-advice-chatbot.git
cd legal-advice-chatbot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download required NLTK data:
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger'); nltk.download('wordnet'); nltk.download('maxent_ne_chunker'); nltk.download('words')"
```

5. Download spaCy model:
```bash
python -m spacy download en_core_web_sm
```

## Usage

1. Start the server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:7860
```

3. Start chatting with the legal assistant!

## Example Queries

- "What are my rights if I'm arrested?"
- "How does bail work?"
- "What makes a contract legally binding?"
- "What are my rights as a tenant?"
- "How is child custody determined?"

## Project Structure

```
legal-advice-chatbot/
├── app.py                 # Main application file
├── legal_knowledge.py     # Legal knowledge base
├── requirements.txt       # Project dependencies
├── README.md             # Project documentation
└── templates/
    └── index.html        # Frontend interface
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This chatbot provides general legal information and should not be considered as legal advice. Always consult with a qualified legal professional for specific legal matters.