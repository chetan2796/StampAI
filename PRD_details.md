STAMP AI – FULL PROJECT PLAN
Voice → Legal Draft → Stamp Preview → Download PDF

PROJECT IDEA
StampAI is a voice-powered legal document generator.
Users speak their content.
AI converts it into proper legal format.
The app prints the content on demo e-stamp templates.
Users preview and download a PDF instantly.

This is for demo/hackathon use only (fake stamps).

CORE FEATURES

Voice to Text

Record user speech

Convert to text

AI Drafting (Gemini)

Convert speech into legal language

Format affidavit/agreement properly

Stamp Template Selection

₹10 Demo

₹20 Demo

₹50 Demo

₹100 Demo

Affidavit Template

Agreement Template

Live Preview

Stamp background

Text overlaid

Export

Download PDF

Print

Optional DOCX

History (optional)

Save previous documents

USER FLOW

Step 1
User clicks Start Recording

Step 2
User speaks:
"Create rental agreement between Ram and Shyam"

Step 3
Speech → text

Step 4
Gemini formats:
Proper legal agreement with headings and signature

Step 5
User selects stamp template

Step 6
Preview appears

Step 7
User downloads PDF

UI LAYOUT

Header:
StampAI
Speak. Draft. Stamp. Download.

Main section:
[ Start Recording Button ]

OR

[ Large Text Area to paste text ]

Dropdown:
Select Stamp Type

[ Generate Document Button ]

Preview panel:
Shows stamp + text

Bottom:
[ Download PDF ] [ Print ]

FAKE DEMO STAMP TEMPLATES (CREATE 6)

Create simple background PNGs with these texts:

stamp10.png
DEMO E-STAMP
₹10
NOT FOR LEGAL USE

stamp20.png
DEMO E-STAMP
₹20
NOT FOR LEGAL USE

stamp50.png
DEMO E-STAMP
₹50
NOT FOR LEGAL USE

stamp100.png
DEMO E-STAMP
₹100
NOT FOR LEGAL USE

affidavit.png
AFFIDAVIT
SAMPLE DOCUMENT
NOT FOR LEGAL USE

agreement.png
LEGAL AGREEMENT
SAMPLE FORMAT
NOT FOR LEGAL USE

You can design these in Canva or Figma.

TECH STACK

Backend:
Python (FastAPI or Flask)

Frontend:
HTML + Tailwind CSS + JavaScript

AI:
Google Gemini API

PDF:
reportlab or weasyprint

Voice:
Web Speech API or speech_recognition

PROJECT FOLDER STRUCTURE

stampai/
main.py
gemini.py
voice.py
pdf_generator.py
templates/
stamp10.png
stamp20.png
stamp50.png
stamp100.png
affidavit.png
agreement.png
static/
requirements.txt

PDF GENERATION LOGIC (CONCEPT)

Load stamp image

Draw image as background

Overlay formatted text

Export PDF

GEMINI PROMPT

Convert the following speech into a properly formatted legal document.
Use formal legal language.
Add headings, date, and signature section.

Content:
{user_text}

HACKATHON DEMO SCRIPT

Click Record

Speak document

Click Generate

Select stamp

Preview shows instantly

Download PDF

Judges see instant automation.

IMPORTANT NOTE

This version uses demo stamps only.
Real e-stamp papers must be purchased from official government portals.
Do not generate fake government stamps in production.

ONE LINE PITCH

StampAI – Speak your legal document and get instant e-stamp ready PDFs.