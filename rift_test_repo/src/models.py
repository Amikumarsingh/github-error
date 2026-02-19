def process_score(score):
    # TYPE_ERROR: Trying to add string to integer
    return score + "10" 

def check_threshold(val):
    # LOGIC: Should be val > 100, but is val < 100
    if val < 100: 
        return "Critical"
    return "Normal"