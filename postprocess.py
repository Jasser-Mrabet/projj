import re

def limit_text(text, max_length=200, max_sentences=5):
    """Limits the output text to a certain number of words/sentences."""
    words = text.split()
    if len(words) > max_length:
        text = " ".join(words[:max_length]) + "..."
    
    # Split by Arabic sentence markers
    sentences = re.split(r'[.!?؟]\s+', text)
    sentences = [s.strip() + '.' for s in sentences if s.strip()]
    
    if len(sentences) > max_sentences:
        text = " ".join(sentences[:max_sentences])

    return text

def remove_repetition(text):
    """Removes excessive repetition from Arabic text."""
    # Split into sentences
    sentences = re.split(r'[.!?؟]\s+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # Remove duplicate sentences
    seen = set()
    unique_sentences = []
    
    for sentence in sentences:
        # Normalize by removing extra spaces
        normalized = ' '.join(sentence.split())
        if normalized not in seen:
            seen.add(normalized)
            unique_sentences.append(sentence)
    
    # Join sentences
    result = '. '.join(unique_sentences)
    if result and not result.endswith(('.', '!', '؟', '?')):
        result += '.'
    
    return result

def normalize_punctuation(text):
    """Normalize Arabic punctuation and spacing."""
    # Fix spacing around punctuation
    text = re.sub(r'\s+', ' ', text)  # Multiple spaces to single
    text = re.sub(r'\s+([.!?؟،])', r'\1', text)  # Remove space before punctuation
    text = re.sub(r'([.!?؟،])\s*', r'\1 ', text)  # Add space after punctuation
    
    # Normalize Arabic quotes
    text = text.replace('"', '"').replace("'", "'")
    text = text.replace('«', '"').replace('»', '"')
    
    return text.strip()

def remove_duplicate_phrases(text, min_phrase_length=3):
    """Remove duplicate consecutive phrases."""
    words = text.split()
    if len(words) < min_phrase_length * 2:
        return text
    
    result_words = []
    i = 0
    
    while i < len(words):
        found_duplicate = False
        
        # Check for phrases starting at position i
        for phrase_len in range(min_phrase_length, len(words) - i + 1):
            phrase = words[i:i+phrase_len]
            
            # Check if this phrase repeats in the next segment
            if i + phrase_len * 2 <= len(words):
                next_phrase = words[i+phrase_len:i+phrase_len*2]
                if phrase == next_phrase:
                    # Skip the duplicate
                    result_words.extend(phrase)
                    i += phrase_len * 2
                    found_duplicate = True
                    break
        
        if not found_duplicate:
            result_words.append(words[i])
            i += 1
    
    return ' '.join(result_words)

def check_keywords_existence(text, keywords):
    """Checks if the original keywords exist in the generated text."""
    found_keywords = [keyword for keyword in keywords if keyword in text]
    return found_keywords

def enforce_keyword_coverage(text, keywords, aggressive=False):
    """
    Ensures all keywords appear in the text.
    If missing, intelligently inserts them in natural positions.
    
    Args:
        text: The generated text
        keywords: List of 3 keywords that must appear
        aggressive: If True, force insertion even if it might feel less natural
    """
    if not text or not keywords:
        return text
    
    text_clean = text
    missing_keywords = []
    
    # Check which keywords are missing
    for keyword in keywords:
        if keyword.strip() and keyword.strip() not in text_clean:
            missing_keywords.append(keyword.strip())
    
    # If all keywords present, return as-is
    if not missing_keywords:
        return text
    
    # Find natural insertion points (end of sentences)
    sentences = re.split(r'[.!?؟]\s+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return text
    
    # Try to naturally integrate missing keywords
    if aggressive:
        # Aggressive mode: Insert missing keywords even if less natural
        connectors = ["و", "بالإضافة إلى", "كما أن", "إضافة إلى"]
        additional_sentences = []
        
        for i, missing_kw in enumerate(missing_keywords[:2]):  # Max 2 additional sentences
            if i == 0:
                # First missing keyword - add as extension
                connector = random.choice(connectors) if len(connences) > 1 else "و"
                additional_sentences.append(f"{connector} يلعب {missing_kw} دوراً مهماً في هذا السياق.")
            else:
                additional_sentences.append(f"كما يساهم {missing_kw} في تعزيز الموضوع.")
        
        if additional_sentences:
            sentences.extend(additional_sentences)
            text_clean = '. '.join(sentences)
            if not text_clean.endswith(('.', '!', '؟', '?')):
                text_clean += '.'
    else:
        # Gentle mode: Try to incorporate in existing sentences
        modified_sentences = sentences.copy()
        
        for missing_kw in missing_keywords:
            # Try to find a sentence where we can naturally add the keyword
            for i, sent in enumerate(modified_sentences):
                # Check if we can add it naturally
                if len(sent.split()) >= 8:  # Only modify longer sentences
                    # Try adding with natural connectors
                    if i == len(modified_sentences) - 1:
                        # Last sentence - can add extension
                        modified_sentences[i] = f"{sent} و يبرز دور {missing_kw} بشكل واضح"
                        break
                    elif "و" in sent or "كما" in sent:
                        # Sentence already has connectors - can add keyword
                        parts = re.split(r'[و،]', sent)
                        if len(parts) >= 2:
                            modified_sentences[i] = f"{sent} و {missing_kw}"
                            break
        
        text_clean = '. '.join(modified_sentences)
        if not text_clean.endswith(('.', '!', '؟', '?')):
            text_clean += '.'
    
    return text_clean

def advanced_postprocess(text):
    """Apply all post-processing steps to the text."""
    # Remove repetitions first
    text = remove_repetition(text)
    
    # Remove duplicate phrases
    text = remove_duplicate_phrases(text)
    
    # Normalize punctuation
    text = normalize_punctuation(text)
    
    # Remove very short or non-Arabic sentences
    sentences = re.split(r'[.!?؟]\s+', text)
    arabic_pattern = re.compile(r'[\u0600-\u06FF]')
    sentences = [s.strip() for s in sentences if s.strip()]
    sentences = [s for s in sentences if len(s.split()) >= 5 and arabic_pattern.search(s)]
    if sentences:
        text = '. '.join(sentences)
        if not text.endswith(('.', '!', '؟', '?')):
            text += '.'

    return text 