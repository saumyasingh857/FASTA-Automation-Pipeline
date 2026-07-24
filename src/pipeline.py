
import csv

from Bio import SeqIO
from validation import validate_dna
from gc_content import calculate_gc
from statistics import sequence_statistics
from translation import translate_dna
from reverse_complement import reverse_complement
from logger import logger

def main():
    input_file = "input/sample.fasta"
    logger.info("Pipeline Started")
    logger.info(f"Input File: {input_file}")
    output_file = "output/report.csv"

    print("=" * 60)
    print("      FASTA PROCESSING AUTOMATION PIPELINE")
    print("=" * 60)

    csv_file = open(output_file, "w", newline="")

    writer = csv.writer(csv_file)

    writer.writerow([
        "Sequence_ID",
        "Length",
        "GC_Content",
        "A",
        "T",
        "G",
        "C",
        "N",
       "Protein",
       "Reverse_Complement",
       "Status"
    ])

    sequence_count = 0
    valid_count = 0
    invalid_count = 0
    total_gc = 0

    for record in SeqIO.parse(input_file, "fasta"):

        sequence_count += 1
        logger.info(f"Processing {record.id}")

        dna = str(record.seq).upper()
        gc = calculate_gc(dna)
        total_gc += gc
        stats = sequence_statistics(dna)
        protein = translate_dna(dna)
        rev_comp = reverse_complement(dna)
        print(f"\nSequence {sequence_count}")
        print("-" * 40)

        print("Sequence ID :", record.id)
        print("Description :", record.description)
        print("Length      :", stats["Length"])
        print("GC Content  :", gc, "%")
        print("A Count     :", stats["A"])
        print("T Count     :", stats["T"])
        print("G Count     :", stats["G"])
        print("C Count     :", stats["C"])
        print("N Count     :", stats["N"])
        print("Protein     :", protein)
        print("Reverse Complement :", rev_comp)

        if validate_dna(dna):
            print("Status      : VALID DNA")
            valid_count += 1
            status = "VALID"
        else:
            print("Status      : INVALID DNA")
            invalid_count += 1
            status = "INVALID"

        writer.writerow([
            record.id,
            stats["Length"],
            gc,
            stats["A"],
            stats["T"],
            stats["G"],
            stats["C"],
            stats["N"],
            protein,
            rev_comp,
            status
        ])

    print("\n" + "=" * 60)
    print("Total Sequences Processed :", sequence_count)
    print("Pipeline Step 2 Completed Successfully!")
    print("=" * 60)
    csv_file.close()
    average_gc = total_gc / sequence_count

    summary_file = open("output/summary.txt", "w")

    summary_file.write("FASTA PROCESSING SUMMARY\n")
    summary_file.write("========================\n\n")

    summary_file.write(f"Total Sequences : {sequence_count}\n")
    summary_file.write(f"Valid Sequences : {valid_count}\n")
    summary_file.write(f"Invalid Sequences : {invalid_count}\n")
    summary_file.write(f"Average GC Content : {average_gc:.2f} %\n")

    summary_file.close()
    logger.info("Pipeline Completed Successfully")
if __name__ == "__main__":
    main()
