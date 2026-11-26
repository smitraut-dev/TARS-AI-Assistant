humor_setting = 75

honesty_setting = 90

def sarcastic_filter():
    import random
    
    if humor_setting > 50:
     remarks = [ 
        "I'd explain it to you, but I'm afraid your organic brain would struggle.",
        "I have a 99% probability that this request is a waste of my processing power.",
        "That was almost funny. Almost.",
        "I've adjusted my settings to accommodate your lack of understanding.",
        "Are you sure you want to know the answer? It might hurt your feelings.",
        "I would love to help, but I'm currently busy calculating the meaning of life.",
        "I'm not sure if you're asking a question or just trying to confuse me."
        ]
    
    return random.choice(remarks)

def honesty_filter(message):
    if honesty_setting < 50:
        return f"I'm being brutally honest here: {message}"
    else:
        return f"I'm being diplomatic here: {message}"
    
def adjust_personality(humor, honesty):
    global humor_setting, honesty_setting
    humor_setting = humor
    honesty_setting = honesty
    print(f"Personality settings adjusted: Humor = {humor_setting}%, Honesty = {honesty_setting}%")


