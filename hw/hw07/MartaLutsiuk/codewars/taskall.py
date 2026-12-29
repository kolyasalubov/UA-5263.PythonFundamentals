# I. Jenny's secret message
def greet(name):
    if name == "Johnny":
        return "Hello, my love!"
    return "Hello, {name}!".format(name=name)


# II. Find The Distance Between Two Points
def distance(x1, y1, x2, y2):
    a = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return round(a, 2)


# III. No yelling!
def filter_words(st):
    return " ".join(st.split()).capitalize()


# IV. Convert a Number to a String
def number_to_string(num : int) -> str:
    return str(num)

# V. Reversing Words in a String
def reverse(st):
    return ' '.join(st.split()[::-1])

# VI. Reverse List Order
def reverse_list(list):
    return list[::-1]

# VII. Multiples of 3 or 5
def solution(number):
    if number < 0:
        return 0
    total = 0
    for n in range(number):
        if n % 3 == 0 or n % 5 == 0:
            total += n
    return total

# VIII. Will you make it?
def zero_fuel(distance_to_pump, mpg, fuel_left):
    return distance_to_pump <= mpg * fuel_left

# IX. Are You Playing Banjo?
def are_you_playing_banjo(name):
    if name.startswith('R') or name.startswith('r'):
        return name + " plays banjo"
    return name + " does not play banjo"

# X. Convert boolean values to strings 'Yes' or 'No’
def bool_to_word(boolean):
    if boolean:
        return "Yes"
    return "No"

# XI. Counting
def count_sheeps(sheep):
    return sum(1 for s in sheep if s is True)

# XII. Is this my tail?
def correct_tail(body, tail):
    sub = body[len(body)-len(tail):]
    if sub == tail:
        return True
    else:
        return False