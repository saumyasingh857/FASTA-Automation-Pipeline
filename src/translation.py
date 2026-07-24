from Bio.Seq import Seq

def translate_dna(sequence):
    """
    Translate DNA sequence into protein.
    """

    dna = Seq(sequence)

    protein = dna.translate(to_stop=False)

    return str(protein)
