# Next Word Prediction Using NLP

A beginner-friendly Python mini-project that predicts possible next words from an input sentence using an N-gram language model.

## Features
- Trains on multiple example sentences.
- Converts text to lowercase and tokenizes words.
- Learns unigram, bigram, and trigram frequency patterns.
- Uses the last two words first, then backs off to the last one word, and finally to overall word frequency.
- Displays up to five possible next words.

## Requirements
- Python 3.9 or newer
- VS Code (recommended)
- No external Python packages are required.

## Run in VS Code

1. Extract the ZIP file.
2. Open the `next_word_prediction_nlp` folder in VS Code.
3. Open `main.py`.
4. Open Terminal > New Terminal.
5. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use:

   ```bash
   py main.py
   ```

6. Enter a sentence, for example:
   - `I am`
   - `natural language`
   - `the next`
   - `python is`

7. Type `exit` to stop.

## How it works

The project uses frequency-based N-gram prediction:

- **Unigram:** frequency of individual words.
- **Bigram:** frequency of the next word after one previous word.
- **Trigram:** frequency of the next word after two previous words.

The program prefers trigram matches, then uses bigram matches, and finally unigram frequency as a fallback.

## Important limitation

This is a small educational model trained only on the sentences in `main.py`. It does not understand meaning like a modern AI language model. Predictions depend on patterns and word frequencies in its training data. Add more varied training sentences to improve its coverage.

## Project structure

```text
next_word_prediction_nlp/
├── main.py
├── README.md
└── requirements.txt
```

## Suggested project video

Record your screen while:
1. Showing the project folder and source code.
2. Running `python main.py` in the VS Code terminal.
3. Testing at least three different inputs.
4. Explaining the N-gram prediction logic.
5. Showing the GitHub repository after uploading.

Suggested video title: **Next Word Prediction Using NLP | Python Mini Project**
