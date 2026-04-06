"""
Legal Knowledge Base for the Chatbot
Contains structured data for different legal categories and their responses
"""

# Legal knowledge base dictionary

legal_knowledge_base = {
    'criminal_law': {
        'keywords': [
            'criminal', 'crime', 'arrest', 'bail', 'jail', 'prison', 'police', 'charge', 'trial', 'guilty', 'innocent',
            'felony', 'misdemeanor', 'warrant', 'sentence', 'conviction', 'defense', 'prosecution', 'court', 'lawyer'
        ],
        'response': "Category: Criminal Law\nIn criminal law, you have several important rights:\n1. Right to remain silent\n2. Right to an attorney\n3. Right to a fair trial\n4. Right to be presumed innocent until proven guilty\n5. Right to confront witnesses against you\n\nIf you're facing criminal charges, it's important to consult with a qualified criminal defense attorney immediately.",
        'follow_ups': {
            "What are my rights if I am arrested?": "If you are arrested, you have the right to remain silent, the right to an attorney, and the right to be informed of the charges against you. You should exercise these rights and avoid answering questions without legal counsel.",
            "What is the difference between a misdemeanor and a felony?": "A misdemeanor is a less serious crime, usually punishable by less than one year in jail or a fine. A felony is a more serious crime, punishable by more than one year in prison. Examples of felonies include robbery and murder; misdemeanors include petty theft and minor assault.",
            "What is the process of getting bail?": "To get bail, you or your attorney must file a bail application in court. The judge will consider factors such as the seriousness of the offense, your criminal history, and risk of flight before granting bail.",
            "What happens during a criminal trial?": "During a criminal trial, the prosecution and defense present evidence and arguments before a judge or jury. The defendant has the right to remain silent, confront witnesses, and have legal representation. The judge or jury then decides guilt or innocence.",
            "What is the role of a defense attorney?": "A defense attorney represents the accused in criminal proceedings, protects their rights, provides legal advice, and advocates for the best possible outcome, including negotiating plea deals or presenting a defense at trial."
        }
    },
    'family_law': {
        'keywords': [
            'divorce', 'marriage', 'child', 'custody', 'alimony', 'support', 'adoption', 'family', 'spouse',
            'separation', 'parent', 'visitation', 'guardianship', 'domestic', 'relationship', 'partner', 'wife', 'husband'
        ],
        'response': "Category: Family Law\nFamily law covers various aspects of family relationships:\n1. Marriage and divorce\n2. Child custody and support\n3. Adoption\n4. Domestic violence\n5. Property division\n\nFor specific family law matters, it's recommended to consult with a family law attorney who can provide personalized guidance.",
        'follow_ups': {
            "What are the grounds for divorce?": "The grounds for divorce vary by jurisdiction but commonly include irreconcilable differences, adultery, abandonment, cruelty, and mutual consent. You should consult local laws or a family law attorney for specifics.",
            "How is child custody determined?": "Child custody is determined by the family court based on the child's best interests, parental fitness, and living arrangements. Both parents may present evidence and arguments before the court makes a decision.",
            "What is the process of adoption?": "The adoption process involves filing a petition with the court, undergoing background checks and home studies, and attending hearings. The court will decide if adoption is in the child's best interests.",
            "How is child support calculated?": "Child support is calculated based on the income of both parents, the needs of the child, and custody arrangements. Courts use guidelines to set the amount.",
            "What is a prenuptial agreement?": "A prenuptial agreement is a contract entered into before marriage that outlines how assets and debts will be divided in the event of divorce. It must be fair and signed voluntarily by both parties.",
            "How do I file for divorce?": "To file for divorce, you must submit a petition to the family court stating the grounds for divorce. The process may involve property division, child custody, and support arrangements.",
            "What are my rights in a divorce?": "In a divorce, you have the right to a fair division of property, child custody arrangements based on the child's best interests, and, if applicable, spousal and child support. You also have the right to legal representation.",
            "What is child custody?": "Child custody refers to the legal rights and responsibilities of parents to care for their children. Courts decide custody based on the child's best interests.",
            "What is the process for getting child custody?": "To get child custody, you must file a petition in family court. The court will consider factors such as the child's best interests, parental fitness, and living arrangements before making a decision.",
            "How is child custody decided?": "Child custody is decided by the family court based on the child's best interests, parental fitness, and living arrangements. Both parents may present evidence and arguments before the court makes a decision.",
            "What is the difference between legal and physical custody?": "Legal custody refers to the right to make major decisions about the child's life, such as education and healthcare. Physical custody refers to where the child lives. Courts may award joint or sole custody for either.",
            "What is alimony?": "Alimony is financial support paid by one spouse to the other after divorce. The amount and duration depend on factors like income, length of marriage, and needs.",
            "How is child support determined?": "Child support is calculated based on the income of both parents, the needs of the child, and custody arrangements. Courts use guidelines to set the amount.",
            "What is adoption?": "Adoption is the legal process of establishing a parent-child relationship between individuals who are not biologically related. It requires court approval and may involve background checks and home studies.",
            "What is domestic violence?": "Domestic violence refers to abusive behavior in a family or relationship setting. Victims can seek protection orders and legal assistance through family courts and support organizations."
        }
    },
    'property_law': {
        'keywords': [
            'property', 'real estate', 'land', 'house', 'rent', 'lease', 'tenant', 'landlord', 'ownership', 'deed',
            'mortgage', 'eviction', 'title', 'boundary', 'zoning', 'apartment', 'flat', 'plot'
        ],
        'response': "Category: Property Law\nProperty law governs the ownership and use of property:\n1. Real estate transactions\n2. Landlord-tenant relationships\n3. Property rights\n4. Property disputes\n5. Property taxes\n\nFor property-related legal issues, consider consulting with a real estate attorney.",
        'follow_ups': {
            "How do I transfer property ownership?": "To transfer property ownership, you must sign a property deed and record it with the local government office. You may need to pay transfer taxes and ensure all legal requirements are met. Consulting a real estate attorney is recommended.",
            "What is a property deed?": "A property deed is a legal document that transfers ownership of real estate from one person to another. It must be signed by the seller and buyer and recorded with the local government to be valid.",
            "How do I evict a tenant?": "To evict a tenant, you must provide written notice as required by law, file an eviction lawsuit in court, and obtain a court order for eviction. The process and requirements vary by jurisdiction.",
            "What is a lease agreement?": "A lease agreement is a contract between a landlord and tenant that outlines the terms of renting property, including rent amount, duration, responsibilities, and rules. Both parties must sign the agreement.",
            "What is a mortgage?": "A mortgage is a loan used to purchase real estate, with the property serving as collateral. If the borrower fails to repay, the lender can foreclose and take ownership of the property.",
            "What is landlord-tenant law?": "Landlord-tenant law governs the rights and responsibilities of landlords and tenants, including rent payments, repairs, eviction procedures, and lease terms. Laws vary by location.",
            "What are property taxes?": "Property taxes are annual taxes paid to local governments based on the assessed value of your property. These taxes fund public services such as schools, police, and infrastructure.",
            "What is zoning?": "Zoning refers to local government regulations that control how land can be used, such as residential, commercial, or industrial purposes. Zoning laws affect building types, property use, and development."
            ,
            "What are my rights as a tenant?": "As a tenant, you have the right to a safe and habitable living environment, protection from unlawful eviction, privacy, and to have repairs made in a timely manner. You also have the right to receive proper notice before rent increases or lease termination. Tenant rights vary by jurisdiction, so check local laws for specifics.",
            "How do I handle a property dispute?": "To handle a property dispute, try to resolve the issue through negotiation or mediation first. If that fails, you may need to file a lawsuit in civil court. It's advisable to consult a property or real estate attorney to understand your rights and options.",
            "What is the process of buying a house?": "The process of buying a house typically involves finding a property, making an offer, signing a purchase agreement, securing financing, conducting inspections, and closing the sale. Legal steps include reviewing contracts, transferring the deed, and registering ownership with local authorities."
        }
    },
    'contract_law': {
        'keywords': [
            'contract', 'agreement', 'lease', 'employment', 'business', 'terms', 'conditions', 'breach', 'enforce',
            'obligation', 'offer', 'acceptance', 'termination', 'liability', 'services', 'deal', 'promise'
        ],
        'response': "Category: Contract Law\nContract law deals with agreements between parties:\n1. Contract formation\n2. Contract terms and conditions\n3. Breach of contract\n4. Contract enforcement\n5. Contract disputes\n\nFor contract-related matters, it's advisable to seek legal counsel from a contract law attorney.",
        'follow_ups': {
            "What makes a contract valid?": "A valid contract requires an offer, acceptance, consideration (something of value exchanged), legal capacity of the parties, and a lawful purpose. All parties must agree voluntarily to the terms.",
            "What is breach of contract?": "A breach of contract occurs when one party fails to fulfill their obligations under the agreement. Remedies may include damages, specific performance, or cancellation of the contract.",
            "How do I enforce a contract?": "To enforce a contract, you may need to file a lawsuit in civil court. The court can order the breaching party to perform or pay damages.",
            "What is a void contract?": "A void contract is an agreement that is not legally enforceable from the start, often because it lacks one or more essential elements or involves illegal activity.",
            "What are contract damages?": "Contract damages are monetary compensation awarded to a party harmed by a breach of contract. Types include compensatory, punitive, and nominal damages, depending on the circumstances."
        }
    },
    'civil_law': {
        'keywords': [
            'civil', 'lawsuit', 'damages', 'compensation', 'injury', 'negligence', 'tort', 'dispute', 'claim',
            'liability', 'settlement', 'court', 'plaintiff', 'defendant', 'case', 'sue', 'legal', 'complaint'
        ],
        'response': "Category: Civil Law\nCivil law covers disputes between individuals or organizations:\n1. Personal injury claims\n2. Property disputes\n3. Contract disputes\n4. Employment disputes\n5. Consumer protection\n\nFor civil law matters, consult with a civil litigation attorney who can help protect your rights.",
        'follow_ups': {
            "How do I file a lawsuit?": "To file a lawsuit, you must prepare a complaint stating your claim, file it with the appropriate court, pay the filing fee, and serve the defendant with the complaint. It's recommended to consult with a civil litigation attorney to ensure your paperwork is correct and deadlines are met.",
            "What is the statute of limitations?": "The statute of limitations is the time limit within which you must file a lawsuit. It varies depending on the type of case and jurisdiction. Consult a lawyer or check local laws for the specific time limits that apply to your situation.",
            "What is small claims court?": "Small claims court is a special court where individuals can resolve disputes involving limited amounts of money quickly and inexpensively, usually without lawyers. Each jurisdiction sets its own monetary limits and procedures.",
            "What is a class action lawsuit?": "A class action lawsuit is a legal action filed by one or more plaintiffs on behalf of a larger group who have suffered similar harm. It allows people to combine their claims into one case, making it more efficient and cost-effective.",
            "What is alternative dispute resolution?": "Alternative dispute resolution (ADR) refers to methods like mediation and arbitration used to resolve disputes outside of court. ADR can be faster, less expensive, and less adversarial than traditional litigation."
        }
    }
}

# Helper function for fuzzy matching and fallback, now supports follow-up answers
import difflib
def get_legal_response(user_input):
    user_input_lower = user_input.lower()
    best_match = None
    best_category = None
    highest_score = 0

    # First, check for follow-up answers (robust: exact and partial match)
    for category, data in legal_knowledge_base.items():
        for followup_q, followup_a in data.get('follow_ups', {}).items():
            # Exact match
            if followup_q.lower() == user_input_lower:
                return followup_a
            # Partial/substring match
            if followup_q.lower() in user_input_lower or user_input_lower in followup_q.lower():
                return followup_a

    # Robust fuzzy matching for category
    for category, data in legal_knowledge_base.items():
        # Direct match for category name (e.g., 'criminal law')
        if category.replace('_', ' ').lower() in user_input_lower:
            return data['response']
        # Direct match for keywords
        for keyword in data['keywords']:
            if keyword in user_input_lower:
                return data['response']
        # Fuzzy match for keywords
        for keyword in data['keywords']:
            score = difflib.SequenceMatcher(None, keyword, user_input_lower).ratio()
            if score > 0.8:
                return data['response']

    return ("Sorry, I couldn't find an exact match for your question. "
            "Please try rephrasing or specify if your question is about criminal, family, property, contract, or civil law.")