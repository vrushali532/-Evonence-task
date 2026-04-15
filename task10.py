import re

def enforce_summary_constraints(summary):
    # Step 1: Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', summary.strip())
    
    # Step 2: Keep only first 2 sentences
    sentences = sentences[:2]
    
    # Step 3: Enforce 50-word limit
    final_sentences = []
    word_count = 0
    
    for sentence in sentences:
        words = sentence.split()
        
        # Check if adding this sentence exceeds 50 words
        if word_count + len(words) <= 50:
            final_sentences.append(sentence)
            word_count += len(words)
        else:
            break  # stop at nearest complete sentence
    
    # Step 4: Join back
    final_summary = " ".join(final_sentences)
    
    return final_summary