import os
import re
from datetime import date
from dotenv import load_dotenv
from google import genai

# Load environment variable safely
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=dotenv_path)


def _fallback_formatter(user_text):
    """
    Smart rule-based legal document formatter used when Gemini API is unavailable.
    Extracts names, amounts, and intent from raw text to create a structured document.
    """
    today = date.today().strftime("%d %B %Y")

    # Try to extract key entities from text
    names = re.findall(r'\b([A-Z][a-z]+ [A-Z][a-z]+|[A-Z][a-z]+)\b', user_text)
    names = [n for n in names if len(n) > 3]  # Filter short words
    amounts = re.findall(r'(?:Rs\.?|₹|INR|USD|\$)\s?[\d,]+|[\d,]+\s?(?:rupees?|dollars?)', user_text, re.IGNORECASE)

    party1 = names[0] if len(names) > 0 else "[Party 1 Full Name]"
    party2 = names[1] if len(names) > 1 else "[Party 2 Full Name]"
    amount = amounts[0] if amounts else "[Amount]"

    # Detect document type from keywords
    text_lower = user_text.lower()
    if any(w in text_lower for w in ['rent', 'rental', 'lease', 'tenant', 'landlord', 'shop', 'flat', 'house']):
        doc_type = "RENTAL AGREEMENT"
        terms = f"""
CLAUSE 1 - PROPERTY
The Landlord agrees to let, and the Tenant agrees to take on rent, the premises described hereunder for the
period and on the terms and conditions stated herein.

CLAUSE 2 - TERM
This agreement shall commence on {today} and shall continue until terminated by either party giving 30
(Thirty) days written notice to the other party.

CLAUSE 3 - RENT
The monthly rent payable shall be {amount}. The rent shall be payable in advance on or before the 5th day
of each calendar month.

CLAUSE 4 - SECURITY DEPOSIT
The Tenant has paid a refundable security deposit of [Deposit Amount] to the Landlord, to be returned at the
end of the tenancy, subject to deductions for any damage beyond normal wear and tear.

CLAUSE 5 - USE OF PREMISES
The Tenant shall use the premises solely for residential/commercial purposes and shall not sublet or assign
the premises without prior written consent of the Landlord.
"""
    elif any(w in text_lower for w in ['service', 'work', 'project', 'freelance', 'consultancy', 'contract']):
        doc_type = "SERVICE AGREEMENT"
        terms = f"""
CLAUSE 1 - SCOPE OF SERVICES
The Service Provider agrees to provide the services as mutually agreed upon between both parties. The
detailed scope of work shall be defined in a separate Schedule of Work attached hereto.

CLAUSE 2 - TERM
This Agreement shall commence on {today} and shall remain in effect until the completion of the agreed
services, unless terminated earlier by either party.

CLAUSE 3 - CONSIDERATION
In consideration of the services rendered, the Client agrees to pay an amount of {amount} as per the
payment schedule mutually agreed upon.

CLAUSE 4 - CONFIDENTIALITY
Both parties agree that all information shared during the engagement shall be kept strictly confidential
and shall not be disclosed to any third party without prior written consent.

CLAUSE 5 - TERMINATION
Either party may terminate this agreement by providing 30 (Thirty) days written notice to the other party.
"""
    elif any(w in text_lower for w in ['affidavit', 'swear', 'oath', 'depose', 'declare', 'solemnly']):
        doc_type = "AFFIDAVIT"
        terms = f"""
I, {party1}, do hereby solemnly affirm and declare as under:

1. That I am a competent person and am fully conversant with the facts of the matter stated herein.

2. That the facts stated herein are true and correct to the best of my knowledge and belief.

3. That I make this affidavit for the purposes stated herein and believe the same to be true.

4. That the contents of this affidavit are based on the documents in my possession which I believe to be
   genuine and authentic.

DEPONENT: {party1}

Verified at _____________ on this {today} that the contents of this affidavit are true and correct
to the best of my knowledge and belief and nothing has been concealed therefrom.
"""
    else:
        doc_type = "GENERAL AGREEMENT"
        terms = f"""
CLAUSE 1 - PARTIES
This Agreement is entered into between {party1} (hereinafter referred to as "First Party") and {party2}
(hereinafter referred to as "Second Party").

CLAUSE 2 - CONSIDERATION
In consideration of the mutual covenants and agreements contained herein, and for other good and valuable
consideration, the receipt and sufficiency of which are hereby acknowledged, the parties agree as follows.

CLAUSE 3 - TERMS
The parties agree to abide by the terms and conditions as set forth in this agreement. Any modification
to this agreement shall be in writing and signed by both parties.

CLAUSE 4 - GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of India.

CLAUSE 5 - DISPUTE RESOLUTION
Any dispute arising out of or in connection with this Agreement shall be resolved through mutual negotiation,
and if not resolved, through arbitration as per the Arbitration and Conciliation Act.
"""

    document = f"""{doc_type}

This {doc_type} (the "Agreement") is entered into as of {today}, by and between:

{party1.upper()} (hereinafter referred to as "First Party")
                                    - AND -
{party2.upper()} (hereinafter referred to as "Second Party")

WHEREAS, the parties desire to enter into this Agreement as described herein,

NOW, THEREFORE, in consideration of the mutual promises and covenants contained herein, the parties
agree as follows:

{terms.strip()}


IN WITNESS WHEREOF, the parties hereto have signed and executed this {doc_type} on the day and year
first written above.


SIGNED BY FIRST PARTY                          SIGNED BY SECOND PARTY

_________________________                      _________________________
{party1}                                        {party2}
Date: {today}                                   Date: {today}


WITNESS 1: ___________________                 WITNESS 2: ___________________

"""
    return document.strip()


def format_legal_document(user_text):
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Try Gemini AI first with retry logic
    if GEMINI_API_KEY:
        try:
            client = genai.Client(api_key=GEMINI_API_KEY)
            prompt = f"""
Convert the following speech into a properly formatted legal document.
Use formal legal language.
Add headings, date, and signature section.
Do not include any Markdown formatting blocks (e.g. ```text or ```md) around your response.

***CRITICAL INSTRUCTION FOR LANGUAGE***: 
You MUST generate the ENTIRE document natively in the exact language the user used or requested in their speech (e.g., if they ask for "Hindi language", write the entire output in Hindi script. Do NOT just output English). If no specific language is mentioned, default to English.

Content:
{user_text}
"""
            import time
            last_error = None
            for attempt in range(2):  # Try twice
                try:
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=prompt,
                    )
                    return response.text.replace('```', '')
                except Exception as e:
                    last_error = e
                    if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e):
                        if attempt == 0:
                            print(f"Gemini rate limited. Trying once more in 15s...")
                            time.sleep(15)
                    else:
                        break  # Non-rate-limit error
            print(f"Gemini unavailable ({last_error}). Using built-in formatter.")
        except Exception as e:
            print(f"Gemini client error: {e}. Using built-in formatter.")

    # Fallback: built-in smart template formatter
    print("Using built-in legal formatter as fallback.")
    return _fallback_formatter(user_text)
