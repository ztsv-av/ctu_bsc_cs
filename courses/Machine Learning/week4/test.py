# keras module for building LSTM
from keras_preprocessing.sequence import pad_sequences
from keras.layers import Embedding, LSTM, Dense, Dropout, Bidirectional
from keras.preprocessing.text import Tokenizer
from keras.callbacks import EarlyStopping
from keras.models import Sequential
import keras.utils as ku
import tensorflow
from tensorflow.keras import regularizers

# set seeds for reproducability
from numpy.random import seed
from tensorflow.python.framework.random_seed import set_random_seed
set_random_seed(2)
seed(1)

import pandas as pd
import numpy as np
import string, os

import warnings
warnings.filterwarnings("ignore")
warnings.simplefilter(action='ignore', category=FutureWarning)


###
# ##Read data
# t = Tokenizer()
# data = open('alice_in_wonderland.txt').read()
# c = data.lower().split("\n")
# t.fit_on_texts(c)
# total_words = len(t.word_index) + 1

# ##Create input sequences using list of tokens
# iseq = []
# for line in c:
#     tl = t.texts_to_sequences([line])[0]
#     for i in range(1, len(tl)):
#         ngs = tl[:i+1]
#         iseq.append(ngs)

# ##Pad sequences 
# max_sequence_len = max([len(x) for x in iseq])
# input_sequences = np.array(pad_sequences(iseq, maxlen=max_sequence_len, padding='pre'))

# ##Create predictors and label
# predictors, label = input_sequences[:,:-1],input_sequences[:,-1]
# label = ku.to_categorical(label, num_classes=total_words)

# ##Initialize model
# model = Sequential()
# model.add(Embedding(total_words, 100, input_length=max_sequence_len-1))
# model.add(Bidirectional(LSTM(150, return_sequences = True)))
# model.add(Dropout(0.2))
# model.add(LSTM(100))
# model.add(Dense(total_words/2, activation='relu', kernel_regularizer=regularizers.l2(0.01)))
# model.add(Dense(total_words, activation='softmax'))
# model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
# print(model.summary())


# ##Train model
# history = model.fit(predictors, label, epochs=100, verbose=1)

# ##Generate output
# def generate_text(seed_text, next_words, model, max_sequence_len):

#     for _ in range(next_words):
#         token_list = t.texts_to_sequences([seed_text])[0]
#         token_list = pad_sequences([token_list], maxlen=max_sequence_len - 1, padding='pre')

#         predicted = np.argmax(model.predict(token_list, verbose=0), axis=-1)

#         output_word = ""
#         for word, index in t.word_index.items():
#             if index == predicted:
#                 output_word = word
#                 print(word)
#                 break
#         seed_text += " " + output_word
#     return seed_text.title()

# print(generate_text('alice makes pizza in the', 10, model, max_sequence_len))
###

##Read txt
data = open('alice_in_wonderland.txt').read()
corpus = data.lower().split("\n")
print('Text: \n', corpus[:10], '\n')

##Generate sequence of n gram tokens
tokenizer = Tokenizer()


def get_sequence_of_tokens(corpus_list):
    ## tokenization
    tokenizer.fit_on_texts(corpus_list)
    #print("tokenizerfi:",tokenizer)
    total_words = len(tokenizer.word_index) + 1
    print("Total Words:", total_words, '\n')
    ## convert data to sequence of tokens
    input_sequences = []
    for line in corpus_list:
        token_list = tokenizer.texts_to_sequences([line])[0]
        for i in range(1, len(token_list)):
            n_gram_sequence = token_list[:i + 1]
            input_sequences.append(n_gram_sequence)
    
    return input_sequences, total_words


inp_sequences, total_words = get_sequence_of_tokens(corpus)

##Check that everything works as intended
print(corpus[0], '\n')
print(inp_sequences[2], '\n')
sequences_to_text = tokenizer.sequences_to_texts([inp_sequences[2]])
print("Sequence: " + str(inp_sequences[2]) + " corresponds to: " + str(sequences_to_text))

##PAdding sequences and obtain variables
def generate_padded_sequences(input_sequences):
    max_sequence_len = max([len(x) for x in input_sequences])
    input_sequences = np.array(pad_sequences(input_sequences, maxlen=max_sequence_len, padding='pre'))

    predictors, label = input_sequences[:, :-1], input_sequences[:, -1]
    label = ku.to_categorical(label, num_classes=total_words)
    return predictors, label, max_sequence_len


predictors, label, max_sequence_len = generate_padded_sequences(inp_sequences)
print(predictors, label, max_sequence_len)

##lstm model architecture
def create_model(max_sequence_len, total_words):
    input_len = max_sequence_len - 1
    model = Sequential()

    # Add Input Embedding Layer
    model.add(Embedding(total_words, 10, input_length=input_len))

    # Add Hidden Layer 1 - LSTM Layer
    model.add(LSTM(100))
    model.add(Dropout(0.1))

    # Add Output Layer
    model.add(Dense(total_words, activation='softmax'))


    model.compile(loss='categorical_crossentropy', optimizer='adam')

    return model


model = create_model(max_sequence_len, total_words)
#model = create_model(2000,2000)
model.summary()

##Training activate (The big button labeled go
model.fit(predictors, label, epochs=100, verbose=1)

##Generate output
def generate_text(seed_text, next_words, model, max_sequence_len):
    for _ in range(next_words):
        token_list = tokenizer.texts_to_sequences([seed_text])[0]
        token_list = pad_sequences([token_list], maxlen=max_sequence_len - 1, padding='pre')
        #predicted = model.predict_classes(token_list, verbose=0)
        predicted = np.argmax(model.predict(token_list, verbose=0), axis=-1)

        output_word = ""
        for word, index in tokenizer.word_index.items():
            if index == predicted:
                output_word = word
                print(word)
                break
        seed_text += " " + output_word
    return seed_text.title()
    #print(seed_text)

print(generate_text('alice makes pizza in the',10, model, max_sequence_len))
#print(seed_text.title())
