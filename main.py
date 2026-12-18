"""
Next Word Prediction Using NLP
A beginner-friendly N-gram language model using Python.
"""

import re
from collections import Counter, defaultdict

TRAINING_SENTENCES = [
    "I am learning natural language processing",
    "I am learning python programming",
    "I am learning machine learning",
    "Natural language processing is interesting",
    "Natural language processing helps computers understand text",
    "Python is a popular programming language",
    "Python is easy to learn",
    "Machine learning is a part of artificial intelligence",
    "Artificial intelligence is changing the world",
    "I want to build an NLP project",
    "I want to learn data science",
    "Students are learning artificial intelligence",
    "The computer processes natural language",
    "The next word prediction model uses context",
    "The model predicts the next word",
    "We use training sentences to learn word patterns",
    "We are building a Python project",
    "Programming is an important skill",
    "Data science uses statistics and programming",
    "This project demonstrates next word prediction",
]


def tokenize(text):
    """Convert text to lowercase word tokens."""
    return re.findall(r"[a-z0-9']+", text.lower())


class NextWordPredictor:
    def __init__(self):
        self.unigrams = Counter()
        self.bigrams = defaultdict(Counter)
        self.trigrams = defaultdict(Counter)
        self.vocabulary = set()

    def train(self, sentences):
        """Learn unigram, bigram, and trigram frequency patterns."""
        for sentence in sentences:
            words = tokenize(sentence)
            if not words:
                continue

            self.unigrams.update(words)
            self.vocabulary.update(words)

            for i in range(len(words) - 1):
                self.bigrams[words[i]][words[i + 1]] += 1

            for i in range(len(words) - 2):
                context = (words[i], words[i + 1])
                self.trigrams[context][words[i + 2]] += 1

    def predict(self, text, limit=5):
        """Predict using trigram context first, then bigram, then unigram."""
        words = tokenize(text)

        if len(words) >= 2:
            context = (words[-2], words[-1])
            candidates = self.trigrams.get(context)
            if candidates:
                return candidates.most_common(limit), "trigram (last two words)"

        if len(words) >= 1:
            candidates = self.bigrams.get(words[-1])
            if candidates:
                return candidates.most_common(limit), "bigram (last word)"

        if self.unigrams:
            return self.unigrams.most_common(limit), "unigram (overall frequency)"

        return [], "no training data"


def main():
    predictor = NextWordPredictor()
    predictor.train(TRAINING_SENTENCES)

    print("=" * 55)
    print("       NEXT WORD PREDICTION USING NLP")
    print("=" * 55)
    print(f"Training sentences: {len(TRAINING_SENTENCES)}")
    print(f"Vocabulary size: {len(predictor.vocabulary)}")
    print("\nType a sentence and press Enter.")
    print("Type 'exit' to close the program.\n")

    while True:
        user_text = input("Enter a sentence: ").strip()

        if user_text.lower() == "exit":
            print("Thank you for using the Next Word Predictor!")
            break

        if not user_text:
            print("Please enter a sentence.\n")
            continue

        predictions, method = predictor.predict(user_text)

        print(f"\nPrediction method: {method}")
        if predictions:
            print("Possible next words:")
            for rank, (word, count) in enumerate(predictions, start=1):
                print(f"{rank}. {word}  (frequency: {count})")
        else:
            print("No predictions available. Add more training sentences.")

        print()


if __name__ == "__main__":
    main()
