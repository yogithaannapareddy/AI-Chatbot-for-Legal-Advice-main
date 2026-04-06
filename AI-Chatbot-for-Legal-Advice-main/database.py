import sqlite3
from datetime import datetime

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect('legal_chat.db')
    c = conn.cursor()
    
    # Create chat history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            category TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create legal questions table
    c.execute('''
        CREATE TABLE IF NOT EXISTS legal_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
    ''')
    
    # Insert default questions if table is empty
    c.execute('SELECT COUNT(*) FROM legal_questions')
    if c.fetchone()[0] == 0:
        default_questions = [
            # Criminal Law Questions
            ('criminal_law', 'What are my rights if I am arrested?', 
             'When arrested, you have the right to remain silent, the right to an attorney, and the right to be informed of the charges against you.'),
            ('criminal_law', 'What is the difference between a misdemeanor and a felony?',
             'A misdemeanor is a less serious crime with shorter jail time (usually less than a year), while a felony is a more serious crime with longer prison sentences.'),
            ('criminal_law', 'What is the process of getting bail?',
             'Bail is set by a judge and allows you to be released from custody while awaiting trial. You may need to pay a percentage of the bail amount.'),
            ('criminal_law', 'What happens during a criminal trial?',
             'A criminal trial involves jury selection, opening statements, witness testimony, cross-examination, closing arguments, and jury deliberation.'),
            ('criminal_law', 'What is the role of a defense attorney?',
             'A defense attorney represents the accused, provides legal advice, builds a defense strategy, and ensures your rights are protected.'),
            
            # Family Law Questions
            ('family_law', 'What are the grounds for divorce?',
             'Common grounds include irreconcilable differences, adultery, abandonment, and cruelty. The specific grounds vary by state.'),
            ('family_law', 'How is child custody determined?',
             'Courts consider the child\'s best interests, including parental fitness, living arrangements, and the child\'s relationship with each parent.'),
            ('family_law', 'What is the process of adoption?',
             'Adoption involves home studies, background checks, court hearings, and finalization. It can be done through agencies or private arrangements.'),
            ('family_law', 'How is child support calculated?',
             'Child support is based on parents\' incomes, number of children, custody arrangements, and state guidelines.'),
            ('family_law', 'What is a prenuptial agreement?',
             'A prenuptial agreement is a contract signed before marriage that outlines how assets will be divided in case of divorce.'),
            
            # Property Law Questions
            ('property_law', 'What are my rights as a tenant?',
             'Tenants have rights to habitable housing, privacy, and protection from discrimination. These rights vary by state.'),
            ('property_law', 'How do I handle a property dispute?',
             'Property disputes can be resolved through negotiation, mediation, or court proceedings, depending on the nature of the dispute.'),
            ('property_law', 'What is the process of buying a house?',
             'The process includes finding a property, making an offer, getting a mortgage, home inspection, and closing.'),
            ('property_law', 'What are property taxes?',
             'Property taxes are annual taxes based on the assessed value of your property, used to fund local services.'),
            ('property_law', 'What is a property deed?',
             'A deed is a legal document that transfers property ownership from one party to another.'),
            
            # Contract Law Questions
            ('contract_law', 'What makes a contract valid?',
             'A valid contract requires offer, acceptance, consideration, mutual intent, and legal capacity.'),
            ('contract_law', 'What is breach of contract?',
             'Breach occurs when one party fails to fulfill their contractual obligations, which may lead to legal remedies.'),
            ('contract_law', 'How do I enforce a contract?',
             'Contract enforcement can be done through negotiation, mediation, or court proceedings.'),
            ('contract_law', 'What is a void contract?',
             'A void contract is invalid from the start and cannot be enforced, often due to illegal terms or lack of capacity.'),
            ('contract_law', 'What are contract damages?',
             'Contract damages are monetary compensation awarded for losses due to breach of contract.'),
            
            # Civil Law Questions
            ('civil_law', 'How do I file a lawsuit?',
             'Filing a lawsuit involves preparing a complaint, filing with the court, and serving the defendant.'),
            ('civil_law', 'What is the statute of limitations?',
             'The statute of limitations is the time limit for filing a lawsuit, which varies by type of case.'),
            ('civil_law', 'What is small claims court?',
             'Small claims court handles minor disputes with simplified procedures and lower filing fees.'),
            ('civil_law', 'What is a class action lawsuit?',
             'A class action allows multiple people with similar claims to sue as a group.'),
            ('civil_law', 'What is alternative dispute resolution?',
             'ADR includes mediation and arbitration as alternatives to court proceedings.')
        ]
        c.executemany('INSERT INTO legal_questions (category, question, answer) VALUES (?, ?, ?)', default_questions)
    
    conn.commit()
    conn.close()

def save_chat(user_message, bot_response, category):
    """Save a chat interaction to the database"""
    conn = sqlite3.connect('legal_chat.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO chat_history (user_message, bot_response, category)
        VALUES (?, ?, ?)
    ''', (user_message, bot_response, category))
    conn.commit()
    conn.close()

def get_chat_history(limit=10):
    """Retrieve recent chat history"""
    conn = sqlite3.connect('legal_chat.db')
    c = conn.cursor()
    c.execute('''
        SELECT user_message, bot_response, category, timestamp
        FROM chat_history
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    history = c.fetchall()
    conn.close()
    return history

def get_questions_by_category(category):
    """Retrieve questions and answers for a specific category"""
    conn = sqlite3.connect('legal_chat.db')
    c = conn.cursor()
    c.execute('''
        SELECT question, answer
        FROM legal_questions
        WHERE category = ?
    ''', (category,))
    questions = c.fetchall()
    conn.close()
    return questions

# Initialize the database when the module is imported
init_db() 