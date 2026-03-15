# 1. take definitions.json, read it in as our data, and use a spaced repetition algorithm to create a long list where each word is encountered less and 
# less often, thus increasing the spacing between encounters as we strengthen our knowledge of the word

import json
import csv

# 1.1 read definitions file and process it
def load_vocab_from_json(file_path):
    '''Load vocab data from a json file'''
    with open(file_path, "r") as f:
        data = json.load(f)
    # for loop to loop over every word and make a new instance of the class for that word, adding to dictionary
    result = {}
    for word, definition in data.items():
        result[word] = VocabCard(word, definition)
    return result 

def write_list_to_csv(words_list, output_file):
    '''Writes a list of words to a csv file with each wrapped in double quotes'''
    with open(output_file, mode="w", newline='', encoding='utf-8') as file:
        writer = csv.writer(file, quoting=csv.QUOTE_ALL)
        for word in words_list:
            writer.writerow([word])
    
    
# 1.2 create a complex object that keeps track of properties about word / define a class for this object with methods 
# & instantiate this class/object for every word
class VocabCard:
    '''Represents a single vocab card'''
    def __init__(self, word, definition, repetitions=0, interval=1, ease_factor=2.5, review_counter=0, is_new=True):
        '''This method defines the arguments or properties expected when we create an instance of this class (vocab card)'''
        self.word = word
        self.definition = definition
        self.repetitions = repetitions
        self.interval = interval
        self.ease_factor = ease_factor
        self.review_counter = review_counter
        self.is_new = is_new
    
    def update_card(self):
        '''handles encounter with word and updating when we should encounter next'''
        if self.repetitions == 0:
            self.interval = 2
        elif self.repetitions == 1:
            self.interval = 4
        else:
            self.interval = round(self.interval * self.ease_factor)
        
        self.repetitions += 1
        self.is_new = False
        
        self.ease_factor = max(1.3, self.ease_factor + 0.1) # increment ease factor slightly
        
        self.review_counter = self.interval
    
    def is_learned(self, max_repetitions=5):
        '''tells if this word is learned completely based on max_reps'''
        return self.repetitions >= max_repetitions
    
# 1.3 create spaced repetition algorithm
def show_word_status(vocab_cards):
    '''Displays the current status of the words, and also returns the due words'''
    due_words = []
    
    for card in vocab_cards.values():
        # check card class assigned to each word and see if it's due for review
        if card.review_counter <= 0 and not card.is_new:
            due_words.append(card)
            
    return due_words

def review_session(vocab_cards, max_repetitions=5):
    '''Reviews words until all are ordered / mastered'''
    history = [] # tracks order of words reviewed or introduced
    total_words_reviewed = 0
    
    # write spaced repetition algo
    while True:
        # reduce review counter for all words
        for card in vocab_cards.values():
            if card.review_counter > 0:
                card.review_counter -= 1
            
        # get words due for review
        due_words = show_word_status(vocab_cards)
        
        # if no due words, introduce a new word as a filler
        if not due_words:
            filler_word = None
            for card in vocab_cards.values():
                if card.is_new:
                    filler_word = card
                    break
            if filler_word:
                filler_word.is_new = False # mark as no longer new
                print(f'Introducing new word {filler_word.word}')
                history.append(filler_word.word)
                total_words_reviewed += 1
                continue
            else:
                all_learned = True
                for card in vocab_cards.values():
                    if not card.is_learned(max_repetitions):
                        all_learned = False
                        break
                    
                if all_learned:
                    print('Congrats, all words have been learned')
                    break
        
        # review the due words
        for card in due_words:
            print(f'Reviewing: {card.word}')
            history.append(card.word) # track word in history
            card.update_card()
            total_words_reviewed += 1
            
    # 1.4 save list of words to a csv file to later be read by game
    # write out history list to csv
    output_file = 'words_history.csv'
    write_list_to_csv(history, output_file)
    print(len(history))

if __name__== '__main__':
    vocab_cards = load_vocab_from_json('definitions.json')
    print('Starting vocab session')
    review_session(vocab_cards)

