import nltk
import re
import pandas as pd
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer ,  PorterStemmer


nltk.download('punkt_tab')
nltk.download("stopwords")
nltk.download('wordnet')

data = pd.read_csv('tripadvisor_hotel_reviews.csv')


data['Reviews_lowercase'] = data['Review'].str.lower()

data["Cleaned_reviews"] = data['Reviews_lowercase'].apply(lambda x: re.sub(r'[^\w\s]', '', x))
print(data['Cleaned_reviews'].head())

en_stopwords = stopwords.words('english')
en_stopwords.remove('not')


data["stopped_reviews"] = data['Cleaned_reviews'].apply(lambda x: ' '.join([word for word in x.split() if word not in en_stopwords]))
print(data['stopped_reviews'].head())
data['tokenize_reviews'] = data['stopped_reviews'].apply(lambda x: word_tokenize(x))
print(data['tokenize_reviews'].head())

ps = PorterStemmer()
data['Stemmed_reviews'] = data['tokenize_reviews'].apply(lambda x: [ps.stem(word) for word in x])
print(data['Stemmed_reviews'].head())
lemmatizer = WordNetLemmatizer()
data['lemmatizer_reviews'] = data['tokenize_reviews'].apply(lambda x: [lemmatizer.lemmatize(word) for word in x])
print(data['lemmatizer_reviews'].head())

unigram = (pd.Series(nltk.ngrams(data['lemmatizer_reviews'].sum(), 1)).value_counts())
print(unigram)