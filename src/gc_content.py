def calculate_gc(sequence):
    """
    Calculate GC percentage of a DNA sequence.
    """

    sequence = sequence.upper()

    g = sequence.count("G")
    c = sequence.count("C")

    gc = ((g + c) / len(sequence)) * 100

    return round(gc, 2)
