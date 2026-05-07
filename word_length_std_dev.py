# Author: Shelby Cox
# GitHub username: shelby-cox
# Date: 05/05/2026
# Description: This program calculates the standard deviation of word lengths in a string.

def word_length_std_dev(text):
    """
    Finds the sample standard deviation of word lengths in a string.
    """

    # Split the string into individual words
    words = text.split()

    # Create an empty list to store word lengths
    word_lengths = []

    # Loop through each word
    for word in words:

        # Find the length of the word
        length = len(word)

        # Add the length to the list
        word_lengths.append(length)

    # Find how many words are in the list
    count = len(word_lengths)

    # Find the average word length
    mean = sum(word_lengths) / count

    # Start total at 0
    total = 0

    # Loop through each word length
    for length in word_lengths:

        # Subtract the mean from the length
        difference = length - mean

        # Square the difference
        squared_difference = difference ** 2

        # Add to the total
        total += squared_difference

    # Divide by (count - 1)
    variance = total / (count - 1)

    # Take the square root
    standard_deviation = variance ** 0.5

    # Return the final answer
    return standard_deviation