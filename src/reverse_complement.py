from Bio.Seq import Seq

def reverse_complement(sequence):
    """
    Return the reverse complement of a DNA sequence.
    """

    dna = Seq(sequence)

    return str(dna.reverse_complement())
