def sequence_statistics(sequence):
    """
    Calculate basic DNA sequence statistics.
    """

    sequence = sequence.upper()

    stats = {
        "Length": len(sequence),
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C"),
        "N": sequence.count("N")
    }

    return stats
