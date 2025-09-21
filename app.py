from flask import Flask, render_template, request
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from collections import defaultdict

# Make sure nltk data is downloaded first:
# import nltk
# nltk.download('punkt')
# nltk.download('stopwords')

app = Flask(__name__)

def summarize_text(text):
    stop_words = set(stopwords.words("english"))
    words = word_tokenize(text.lower())

    freq_table = defaultdict(int)
    for word in words:
        if word not in stop_words and word.isalpha():
            freq_table[word] += 1

    sentences = sent_tokenize(text)
    sentence_score = defaultdict(int)

    for sentence in sentences:
        for word, freq in freq_table.items():
            if word in sentence.lower():
                sentence_score[sentence] += freq

    # Pick top 30% of sentences
    select_length = max(1, int(len(sentences) * 0.3))
    summarized_sentences = sorted(sentence_score, key=sentence_score.get, reverse=True)[:select_length]
    summary = " ".join(summarized_sentences)
    return summary.strip()

@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    text = ""
    if request.method == "POST":
        text = request.form["text"]
        if text.strip():
            summary = summarize_text(text)
    return render_template("index.html", summary=summary, text=text)

if __name__ == "__main__":
    app.run(debug=True)
