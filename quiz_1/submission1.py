import collections
import math

"""In this problem, you will implement a bunch of short functions. The main purpose of this exercise is to familiarize yourself with Python, but as a bonus, the functions that you will implement will come in handy in subsequent homeworks.

Do not import any outside libraries (e.g. numpy). Only standard python libraries and/or the libraries imported in the starter code are allowed."""


############################################################
# Problem a
# UNFINISHED
def findAlphabeticallyLastWord(text: str):
    """
    Given a string |text|, return the word in |text| that comes last
    alphabetically (that is, the word that would appear last in a dictionary).
    A word is defined by a maximal sequence of characters without whitespaces.
    You might find max() and list comprehensions handy here.    
    """
    # BEGIN_YOUR_CODE (our solution is 1 line of code, but don't worry if you deviate from this)
    words = text.split()
    # Need to sort words alphabetically
    # END_YOUR_CODE

############################################################
# Problem b

def euclideanDistance(loc1, loc2):
    """
    Return the Euclidean distance between two locations, where the locations
    are pairs of numbers (e.g., (3, 5)).
    """
    # BEGIN_YOUR_CODE (our solution is 1 line of code, but don't worry if you deviate from this)
    return sqrt(
        pow(loc2[0] - loc1[0], 2) + pow(loc2[1] - loc1[1], 2)
    )
    raise Exception("Not implemented yet")
    # END_YOUR_CODE

############################################################
# Problem c

def mutateSentences(sentence: str):
    """
    Given a sentence (sequence of words), return a list of all "similar"
    sentences.
    We define a sentence to be similar to the original sentence if
      - it as the same number of words, and
      - each pair of adjacent words in the new sentence also occurs in the original sentence
        (the words within each pair should appear in the same order in the output sentence
         as they did in the orignal sentence.)
    Notes:
      - The order of the sentences you output doesn't matter.
      - You must not output duplicates.
      - Your generated sentence can use a word in the original sentence more than
        once.
    Example:
      - Input: 'the cat and the mouse'
      - Output: ['and the cat and the', 'the cat and the mouse', 'the cat and the cat', 'cat and the cat and']
                (reordered versions of this list are allowed)
    """
    # BEGIN_YOUR_CODE (our solution is 17 lines of code, but don't worry if you deviate from this)
    # Create a dictionary that says which words are adjacent to each word
    words = sentence.split()
    num_words_in_original_sentence = len(words)
    adjacents = {}

    # iterate through the words
    for i in len(words):
        # get the current and previous word
        current_word = words[i]
        previous_word = words[i-1] if i > 0 else None

        # if the previous word exists, record the current word as adjacent to the previous
        if previous_word:
            if current_word not in adjacents.get(previous_word, []):
                adjacents[previous_word] = adjacents.get(previous_word, []) + [current_word]

    # create an array to hold all the mutated sentences
    mutated = []

    # create a stack where we will build sentences depth first
    stack = words
    while len(stack) > 0:
        # get the last sentence in the stack
        current_sentence = stack.pop()
        words_in_sentence = current_sentence.split()

        # if the number of words in the mutated sentence is equal to the number of words in the original sentence, stop
        if len(words_in_sentence) == num_words_in_original_sentence:
            mutated.append(current_sentence)
            continue

        # otherwise, get the possible next words
        last_word_in_sentence = current_sentence.split()[-1]
        possible_next_words = adjacents[last_word_in_sentence]

        # add each new possibility into the stack (if they don't exist there already)
        for next_word in possible_next_words:
            new_sentence = current_sentence + " " + next_word
            if not new_sentence in stack and not new_sentence in mutated:
                stack.append(new_sentence)

    return mutated
    raise Exception("Not implemented yet")
    # END_YOUR_CODE

############################################################
# Problem d

def sparseVectorDotProduct(v1: dict, v2: dict):
    """
    Given two sparse vectors |v1| and |v2|, each represented as collections.defaultdict(float), return
    their dot product.
    You might find it useful to use sum() and a list comprehension.
    This function will be useful later for linear classifiers.
    Note: A sparse vector has most of its entries as 0
    The keys of the sparse vector can be any type. For example, an input could be {'a': 1.0, 'b': 2.0}
    """
    # BEGIN_YOUR_CODE (our solution is 4 lines of code, but don't worry if you deviate from this)
    v1_keys = v1.keys()
    v2_keys = v2.keys()
    dot_product = 0

    for i in len(v1_keys):
        dot_product += v1[v1_keys[i]] * v2[v2_keys[i]]

    return dot_product
    raise Exception("Not implemented yet")
    # END_YOUR_CODE

############################################################
# Problem e

def incrementSparseVector(v1, scale, v2):
    """
    Given two sparse vectors |v1| and |v2|, perform v1 += scale * v2.
    Do not modify v2 in your implementation.
    This function will be useful later for linear classifiers.
    """
    # BEGIN_YOUR_CODE (our solution is 2 lines of code, but don't worry if you deviate from this)
    v1_keys = v1.keys()
    v2_keys = v2.keys()

    for i in len(v1_keys):
        v1[v1_keys[i]] += scale * v2[v2_keys[i]]

    return v1
    raise Exception("Not implemented yet")
    # END_YOUR_CODE

############################################################
# Problem f
# UNFINISHED
def computeLongestPalindromeLength(text: str):
    """
    A palindrome is a string that is equal to its reverse (e.g., 'ana').
    Compute the length of the longest palindrome that can be obtained by deleting
    letters from |text|.
    For example: the longest palindrome in 'animal' is 'ama' and it's length is 3.
    Your algorithm should run in O(len(text)^2) time.
    You should first define a recurrence before you start coding.
    """
    # BEGIN_YOUR_CODE (our solution is 14 lines of code, but don't worry if you deviate from this)
    # Base case: All strings of length 0 and 1 are palindromes
    # Induction: If strings of length n-2 are palindromes, and we can find a pair of letters (one from each end) we can extend the palindrome
    # Data will be stored as:
    # {
    #     "string": "ama",
    #     "start": 0,
    #     "end": 4
    # }

    stack = []
    for i in len(text):
        char = text[i]
        stack.append({
            "string": char,
            "start": i,
            "end": i + 1
        })
        stack.append({
            "string": "",
            "start": i,
            "end": i
        })

    while len(stack) > 0:
        current_palindrome = stack.pop()

        # search for pairs of letters to add to the palindrome

        left_side = []
        for i in range(0, current_palindrome.start):
            left_side.append({
                "string": text[i],
                "start": i,
                "end": i + 1
            })

        right_side = []
        for i in range(current_palindrome.end, len(text)):
            right_side.append({
                "string": text[i],
                "start": i,
                "end": i + 1
            })

        
        for letter in common_letters:
            stack.append({
                "string": letter + current_palindrome.string + letter,
                "start": 0,
                "end": 10
            })
        

    raise Exception("Not implemented yet")
    # END_YOUR_CODE
