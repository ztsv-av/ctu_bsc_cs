from math import ceil

def main():
    continue_loop = True        #sentinel-controlled loop variable
    while continue_loop:
        more_words = True       #another sentinel-controlled loop variable
        words_list = []
        while more_words:
            word = input('Input word (minimum 8 words separated by "enter"): ')
            words_list.append(word)
            if len(words_list) < 8:     #check if user inputed no less than 8 words
                continue
            else:
                more = input('More words ? (input "y" or "n"): ')
                more_words = True if more == 'y' else False

        #call all nessesary functions
        incr_len(words_list)
        decr_len(words_list)
        most_vowels(words_list)
        least_vowels(words_list)
        cap_chars(words_list)
        reverse_order(words_list)
        fold_middle(words_list)

        loop = input('Process another list ? (input "y" or "n"): ')     #check if user want 
                                                                        #to process another list of words
        continue_loop = True if loop == 'y' else False




def incr_len(words):
    incr_words = sorted(words, key=len)     #sort by length
    print(incr_words)

def decr_len(words):
    decr_words = sorted(words, key=len, reverse=True)       #sort by length but reverse list
    print(decr_words)

def most_vowels(words):
    most_vw = sorted(words, key=lambda word: sum(vowel in 'aeiouyAEIOUY' for vowel in word), reverse=True)      #sort by the number of vowels 
                                                                                                                #in each word(y and all 
                                                                                                                #capital letters included)
    print(most_vw)

def least_vowels(words):
    least_vw = sorted(words, key=lambda word: sum(vowel in 'aeiouyAEIOUY' for vowel in word), reverse=False)        #sort by the number of vowels
                                                                                                                    #in each word(y and all 
                                                                                                                    #capital letters included) but reverse list
    print(least_vw)

def cap_chars(words):       #capitalize every 2nd character in each word
    capitalized = []
    for word in words:
        cap_word = ''
        i = 0
        for i in range(len(word)):
            letter = word[i]        #take i-th letter from each word
            if i % 2 == 0:          #index of the letter is even - capitalize it
                letter = word[i].upper()
            cap_word += letter
        capitalized.append(cap_word)
    print(capitalized)

def reverse_order(words):       #reverse order of letters in each word
    reversed_ord = []
    for word in words:
        word = word[::-1]       #reverse order of letters in a word
        reversed_ord.append(word)
    print(reversed_ord)

def fold_middle(words):         #fold words on middle in list
    folded = []
    middle = ceil(len(words)/2) - 1     #calculate the index of the middle of the list
    first_half = words[:middle]         #take first half of the list up to the middle word
    second_half = words[middle + 1:]      #take second half of the list after the middle word
    folded = second_half + [words[middle]] + first_half         #sum first half and middle
                                                                #word and second half toghether (concatunation)
    print(folded)

main()