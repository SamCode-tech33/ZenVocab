# 2. create a game, where a user has to get through as many items in the list, scored upon failure
import csv
import json


# 2.1 create the files to read both the long list of space-repeated words to loop over them, 
# testing user until failure. Plus show the word definitions on first occurance
def load_words_from_csv(file_path):
    '''Loads a list of words from a csv file'''
    with open(file_path, 'r') as f:
        reader = csv.reader(f)
        words = []
        for row in reader:
            if row:
                words.append(row[0])
        return words
    
def load_definitions_from_json(file_path):
    '''Load definitions from json file'''
    with open(file_path, 'r') as f:
        definitions = json.load(f)
    return definitions

# 2.2 define a continuous while loop, that tests the user on each word, and only exits when the words are mastered
def test_user(words, definitions):
    '''Tests the user on the words and definitions'''
    
    top_score = 0
    encountered_words = set() # track words already encountered
    
    for word in words:
        print(f'\nWord: {word}')
        
        # If we have a word that isn't defined, skip
        if word not in definitions:
            print('Definition not found for this word. Skipping...')
            
        definition = definitions[word]
        
        # for first time words, show definition
        if word not in encountered_words:
            print(f'{word} -> {definition}')
            
        user_input = input('Answer: ')
        
        # Check if user input matches definition
        if user_input.lower() != definition.lower():
            print('\nGame Over!')
            print(f'Top Score: {top_score}')
            print(f'You failed on the word: {word}')
            print(f'Correct Definition: {definition}')
            return
        
        # add the word to encountered_words
        encountered_words.add(word)
        top_score += 1
        print('Correct')
        
    # We have finished the for loop, user won game
    print('/nCongratulations, you have finished the game')
    print(f'Top Score: {top_score}')
            

# 2.3 new high score when they fail or win and command to start again.
if __name__ == "__main__":
    # file paths
    csv_file_path = 'words_history.csv'
    json_file_path = 'definitions.json'
    
    #load data
    words = load_words_from_csv(csv_file_path)
    definitions = load_definitions_from_json(json_file_path)
    
    # start the game
    print('\nWelcome to the Advanced Words Game!')
    test_user(words, definitions)