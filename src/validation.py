def validate_dna(sequence):
    """
    Check whether a DNA sequence contains only valid nucleotides.
    """

    valid_bases = {"A", "T", "G", "C", "N"}

    sequence = sequence.upper()

    for base in sequence:
        if base not in valid_bases:
            return False

    return True
