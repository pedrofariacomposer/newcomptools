from typing import Dict, Sequence, List
from itertools import chain, combinations
#from collections import Iterable, defaultdict
from collections import defaultdict
from numpy import array, reshape
from random import choice


def interval_class(
    pitch1: int,
    pitch2: int,
) -> int:
    """Finds the interval class between two pitches or pitch-classes.
    """

    diff_mod_12 = abs(pitch1 - pitch2) % 12
    if diff_mod_12 > 6:
        diff_mod_12 = 12 - diff_mod_12

    return diff_mod_12


def interval_vector(
    pitches: Sequence,
) -> List:
    """Finds the interval vector of a sequence of pitches or pitch-classes.
    """

    interval_class_vector = [0] * 6
    for i in range(len(pitches)):
        for k in range(i + 1, len(pitches)):
            interval_class_result = interval_class(pitches[i], pitches[k])
            interval_class_vector[interval_class_result - 1] += 1
    return interval_class_vector


def index_vector(
    pcset: Sequence,
) -> List:

    """Returns the index vector of a pitch class set.
    """

    all_sums = [[x, y] for x in pcset for y in pcset if x <= y]
    vector = [0] * 12
    for i in all_sums:
        soma = sum(i) % 12
        if len(set(i)) == 1:
            vector[soma] += 1
        else:
            vector[soma] += 2
    return vector


def retrograde(
    sequence: Sequence,
) -> List:

    """Finds the retrograde of any sequence.
    """

    return list(reversed(sequence))


def transposition(
    pitches: Sequence,
    transposing_factor: int,
) -> List:

    """Transposes a sequence of MIDI pitches or pitch classes.
    """
    result = []
    for p in pitches:
        result.append(p + transposing_factor)
    if max(pitches) <= 11:
        result = [x % 12 for x in result]
    return result



def intervals(
    pitches: Sequence,
    icclass: bool = False,
) -> List:

    """Finds the interval sequence of a sequence of MIDI pitches or pitch classes.
    """

    if max(pitches) <= 11:
        if icclass == True:
            return[interval_class(pitches[i+1],pitches[i]) for i in range(len(pitches)-1)]
        else:
            return [(pitches[i+1]-pitches[i]) % 12 for i in range(len(pitches)-1)]
    else:
        return [pitches[i+1]-pitches[i] for i in range(len(pitches)-1)]


def start_sequence_pitches(
    first_pitch: int,
    interval_sequence: List,
) -> List:

    """"Given a first pitch and an interval sequence, creates a pitch sequence.
    """

    new_sequence = [first_pitch]
    for interval in interval_sequence:
        new_pitch = new_sequence[-1] + interval
        new_sequence.append(new_pitch)
    
    return new_sequence


def inversion(
    pitches: Sequence,
    factor: int = 0
) -> List:

    """Inverts a sequence of pitch classes or a sequence of MIDI pitches.
    """

    if max(pitches) <= 11:
        return transposition([(12-pitch_class) % 12 for pitch_class in pitches],factor)
    else:
        intervals_pitches = [-x for x in intervals(pitches)]
        return start_sequence_pitches(pitches[0],intervals_pitches)


def multiplication(
    pitch_class_sequence: Sequence,
    multiplying_factor: int,
) -> List:

    """Multiplies each pitch class in a sequence by a integer.
    """

    return [(pitch_class * multiplying_factor) % 12 for pitch_class in pitch_class_sequence]


def rotate_sequence(
    sequence: Sequence,
    new_first_element_index: int,
) -> List:

    """Rotates any sequence, making it start on the new given index
    """

    sequence_copy_list = [element for element in sequence]
    return sequence_copy_list[new_first_element_index:] + sequence_copy_list[:new_first_element_index]


def all_rotations(
    sequence: Sequence,
)-> List:

    """Returns all the rotations of a given sequence, including the original sequence.
    """

    all_rotations_list = []
    for i in range(len(sequence)):
        all_rotations_list.append(rotate_sequence(sequence,i))
    
    return all_rotations_list


### Functions for Normal Form and Prime Form ###


def most_compact(
    a: Sequence,
    b: Sequence,
) -> Sequence:

    """ Compares two lists and returns the one that is more compact, as defined by Forte and Straus.
    Function written by Raphael Santos.
    """

    for i in range(len(a) - 1, 0, -1):
        a_diff = (a[i] - a[0]) % 12
        b_diff = (b[i] - b[0]) % 12
        if a_diff < b_diff:
            return a
        elif a_diff > b_diff:
            return b
    if a[0] < b[0]:
        return a
    else:
        return b


def normal_form(
    pcset: Sequence,
) -> Sequence:

    """Returns the Normal Form of a sequence of pitch classes.
    Function written by Raphael Santos.
    """

    uniques = list(set(pcset))
    uniques.sort()
    best = uniques
    for i in range(1, len(uniques)):
        best = most_compact(best, rotate_sequence(uniques, i))
    return best


def prime_form(
    pitch_classes: Sequence,
) -> List:

    """Returns the Prime Form of a sequence of pitch classes.
    Function written by Raphael Santos.
    """
    normal = normal_form(pitch_classes)
    normal_inv = normal_form(inversion(pitch_classes))
    norm = transposition(normal, -normal[0])
    inv = transposition(normal_inv, -normal_inv[0])
    prime = norm
    if inv < norm:
        prime = inv
    return prime

def _series_pairs(series, intervals=[3,4]):
    pairs = dict()
    for i, el in enumerate(series):
        point = i + 1
        condition = True
        while condition:
            pair = series[point % len(series)]
            interval = (pair - el) % 12
            if interval in intervals:
                pairs[el] = pair
                condition = False
            else:
                point += 1
    return pairs


def vert(series, chord_size = 4, intervals=[3,4]):
    result = []
    pairs = _series_pairs(series, intervals=intervals)
    for el in series:
        first_el = el
        chord = [first_el]
        while len(chord) != chord_size:
            new_el = pairs[chord[-1]]
            chord.append(new_el)
        result.append(chord)
    return result


