import spacy
import re
from textblob import TextBlob

nlp = spacy.load("en_core_web_sm")

def backend_process(text):
    
    text = re.sub(r"\ba ([aeiouAEIOU])", r"an \1", text)
    text = re.sub(r"\ban ([^aeiouAEIOU])", r"a \1", text)

    
    blob = TextBlob(text)
    corrected = str(blob.correct())

    
    doc = nlp(corrected)
    pos_tags = [(token.text, token.pos_) for token in doc]

    
    errors = []
    if text != corrected:
        errors.append("Spelling/grammar corrected")

    return corrected, errors, pos_tags