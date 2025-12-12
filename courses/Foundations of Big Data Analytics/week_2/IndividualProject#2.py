import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer

tweets_meta = pd.read_csv('Tweets.csv')

tweets_texts = tweets_meta['text'].values
tweets_corpus = ' '.join(tweets_texts)

bad_freq_tfidf = {'frequency': 0, 'tf-idf': 0}
good_freq_tfidf = {'frequency': 0, 'tf-idf': 0}

for tweet_text in tweets_texts:

    # remove all non-alphanumeric characters
    # tweet_text = re.sub('[^0-9a-zA-Z]+', ' ', tweet_text)

    # lowercase each letter
    tweet_text = tweet_text.lower()

    # split all words by space
    words = tweet_text.split(' ')
    
    for word in words:

        if word == 'bad':
            print(tweet_text)
            bad_freq_tfidf['frequency'] += 1
        
        elif word == 'good':
            print(tweet_text)
            good_freq_tfidf['frequency'] += 1


vectorizer = TfidfVectorizer()
vector = vectorizer.fit_transform([tweets_corpus])
feature_names = vectorizer.get_feature_names()
dense = vector.todense()
dense_list = dense.tolist()[0]

# find index of 'bad' and 'good' words in feature_names to access tf-idf value in dense_list
bad_index = feature_names.index('bad')
bad_tfidf = dense_list[bad_index]
bad_freq_tfidf['tf-idf'] = bad_tfidf

good_index = feature_names.index('good')
good_tfidf = dense_list[good_index]
good_freq_tfidf['tf-idf'] = good_tfidf

tweets_meta['"Bad" Frequency'] = [bad_freq_tfidf['frequency']] + ['']*(len(tweets_meta)-1)
tweets_meta['"Good" Frequency'] = [good_freq_tfidf['frequency']] + ['']*(len(tweets_meta)-1)
tweets_meta['"Bad" TF-IDF'] = [bad_freq_tfidf['tf-idf']] + ['']*(len(tweets_meta)-1)
tweets_meta['"Good" TF-IDF'] = [good_freq_tfidf['tf-idf']] + ['']*(len(tweets_meta)-1)

tweets_meta.to_csv('Tweets_new.csv', index=False)

# # create tf-idf dataframe and save it
# tweets_tfidf = pd.DataFrame(dense_list, columns=feature_names)
# tweets_tfidf.to_csv('Tweets_TF-IDF.csv', index=False)
