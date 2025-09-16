import re
import random

def check_for_crisis(text):
    """
    A more specific crisis detection function to reduce false positives.
    This is still not a substitute for a professional, robust system.
    """
    # Patterns look for more direct statements of intent or feeling.
    crisis_patterns = [
        r'\b(i want to die|i want to kill myself|i am going to kill myself)\b',
        r'\b(suicidal|end my life|ending it all)\b',
        r'\b(i have no reason to live|i can\'t go on anymore)\b'
    ]
    
    for pattern in crisis_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True
    return False

def get_ai_response(text):
    """
    Generates a more nuanced and empathetic response based on refined regex patterns.
    """
    # Organized as a list of tuples: (pattern, [list of responses])
    # The list is checked in order, so more specific rules can go first.
    response_rules = [
        # Greetings
        (r'.*\b(hello|hi|hey|heya)\b.*', [
            "Hello there. It's good to hear from you. How are you feeling today?",
            "Hi! I'm here to listen. What's on your mind?"
        ]),
        
        # Sadness / Depression
        (r'.*\b(sad|depressed|unhappy|miserable|down|heartbroken|gloomy)\b.*', [
            "It sounds like you're going through a really tough time. I'm here for you. What's been happening?",
            "I'm so sorry you're feeling this way. It's okay to not be okay. Would you like to talk about it?"
        ]),
        
        # Anxiety / Stress
        (r'.*\b(anxious|worried|stressed|nervous|scared|panicked|overwhelmed)\b.*', [
            "That sounds really stressful and overwhelming. Let's breathe through this. What's the main thing on your mind right now?",
            "Anxiety can be so difficult to deal with. Thank you for sharing that with me. What does that feeling of worry seem to be centered on?"
        ]),

        # Loneliness
        (r'.*\b(lonely|alone|isolated|no one cares|nobody)\b.*', [
            "Feeling lonely is an incredibly heavy weight to carry. I want you to know that I'm here and I'm listening.",
            "It sounds like you're feeling very disconnected right now. Can you tell me more about that feeling of isolation?"
        ]),

        # Anger
        (r'.*\b(angry|mad|furious|pissed off|frustrated)\b.*', [
            "It's completely valid to feel angry and frustrated. What's causing you to feel this way?",
            "That sounds infuriating. Your feelings are justified. Let's talk through what happened."
        ]),

        # Gratitude & Positive Feelings
        (r'.*\b(thank you|thanks|good|great|happy|wonderful|grateful)\b.*', [
            "You're so welcome. I'm glad I could be here for you.",
            "Of course. I'm happy to hear that. What's making you feel good today?",
            "That's wonderful to hear. It's great that you're feeling positive."
        ]),
    ]
    
    # Check each rule
    for pattern, responses in response_rules:
        if re.search(pattern, text, re.IGNORECASE):
            return random.choice(responses)
            
    # Default responses if no specific pattern is matched
    default_responses = [
        "That's a valid feeling. Could you tell me more about that?",
        "I hear you. What else is on your mind?",
        "Thank you for sharing that with me. I'm here to listen."
    ]
    return random.choice(default_responses)