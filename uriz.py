# Function that returns the sentiment of a text using TextBlob and coloring answer with colorama
# Program should continuously take user input from keyboard and run in loop until the user types "exit"

import colorama
from textblob import TextBlob

def sentiment(text):
    
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    if sentiment > 0:
        return colorama.Fore.GREEN + "Positive"
    elif sentiment < 0:
        return colorama.Fore.RED + "Negative"
    else:
        return colorama.Fore.YELLOW + "Neutral"

while True:
    text = input("Enter text: ")
    if text == "exit":
        break
    print(sentiment(text))
    print(colorama.Fore.RESET)
    

