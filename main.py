def bubble_sort(items):
    """Return a sorted copy of items using bubble sort.

    The original sequence is not modified.
    """
    # This function has been refactored.
    # Restrict each pass to the portion that may still be unsorted.
    result = list(items)
    end = len(result)

    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap

    return result

def sum_of_squares(numbers):
    """Return the sum of the squares of all numbers."""
    # This function has been simplified.
    return sum(number * number for number in numbers)