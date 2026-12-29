def response(hey_bob: str) -> str:
    if hey_bob.strip() == "":
        return "Fine. Be that way!"
    is_question = hey_bob.rstrip().endswith("?")

    is_yelling = hey_bob.isupper() and any(i.isalpha() for i in hey_bob)

    if is_question and is_yelling:
        return "Calm down, I know what I'm doing!"
    elif is_yelling:
        return "Whoa, chill out!" 
    elif is_question:
        return "Sure."
    else:
        return "Whatever."
        
    
