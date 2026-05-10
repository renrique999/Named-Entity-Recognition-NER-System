# ==========================================
# Named Entity Recognition using spaCy
# ==========================================

import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# ==========================================
# Sample Text
# ==========================================

text = """
Elon Musk visited India in January 2025.
He invested 5 million dollars in Tesla.
Microsoft and Google also opened offices in Mumbai.
"""

print("\nOriginal Text:\n")
print(text)

# ==========================================
# Process Text
# ==========================================

doc = nlp(text)

print("\nNamed Entities:\n")

# ==========================================
# Extract Entities
# ==========================================

for ent in doc.ents:

    print(
        "Entity:",
        ent.text,
        "| Label:",
        ent.label_
    )