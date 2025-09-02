# YAHOO FINANCE SOURCE

#pip install transformers feedparser requests
#pip3 install torch torchvision torchaudio
#https://huggingface.co/ProsusAI/finbert

import feedparser
from transformers import pipeline

pipe = pipeline("text-classification", model="ProsusAI/finbert")

# print(pipe('Bitcoin rallies for another 12% as stockmarket dumps 3% on the week.'))

ticker = 'BTC'
keyword = 'BTC'

rss_url = f'https://finance.yahoo.com/rss/headline?s={ticker}'

feed = feedparser.parse(rss_url)

total_score = 0
num_articles = 0

for i, entry in enumerate(feed.entries):
    if keyword.lower() not in entry.summary.lower():
        continue

    print(f'Title: {entry.title}')
    print(f'Link: {entry.link}')
    print(f'Published: {entry.published}')
    print(f'Summary: {entry.summary}')

    sentiment = pipe(entry.summary)[0]

    print(f'Sentiment {sentiment["label"]}, Score: {sentiment["score"]}')
    print('-' * 40)

    if sentiment['label'] == 'positive':
        total_score += sentiment['score']
        num_articles += 1

    elif sentiment['label'] == 'negative':
        total_score -= sentiment['score']
        num_articles += 1

final_score = total_score / num_articles
print(f'Overall Sentiment: {"Positive if total" if final_score >= 0.15 else "Negative" if final_score <= -0.15 else "Neutral"} {final_score}')