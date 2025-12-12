from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

nltk.download('vader_lexicon')

class SentimentModel:
    def __init__(self):
        self.model = SentimentIntensityAnalyzer()
    
    def score(self, text):
        if not text:
            return 0
        
        score = self.model.polarity_scores(text)
        return score["compound"]