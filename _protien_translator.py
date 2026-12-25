# project 03: mRNA to protien translator
# biotech concept: central dogma translation (reading 3-base mRNA codons into amino acids)
# python concepts: dictionaries {}, range(0, len, 3), string slicing, break

print("=== mRNA to  protien translator ===")

# standard genetic code dictionary (mRNA codon -> amino acid)
codon_table = {
  "AUG": "Met (start)",
  "UUU": "Phe", "UUC": "Phe",
  "UUA": "Leu", "UUG": "Leu", "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
  "AUU": "Ile", "AUC": "Ile", "AUA": "Ile",
  "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
  "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser", "AGU": "Ser", "AGC": "Ser",
  "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
  "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
  "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
  "UAU": "Tyr", "UAC": "Tyr",
  "CAU": "His", "CAC": "His",
  "CAA": "Gln", "CAG": "Gln",
  "AAU": "Asn", "AAC": "Asn",
  "AAA": "Lys", "AAG": "Lys",
  "GAU": "Asp", "GAC": "Asp",
  "GAA": "Glu", "GAG": "Glu",
  "UGC": "Cys", "UGC": "Cys",
  "UGG": "Trp",
  "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg", "AGA": "Arg", "AGG": "Arg",
  "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",
  "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"
}

# get mRNA sequence from user
mrna_seq = input("enter an mRNA sequence (e.g., AUGUUUGGCUAA): ").upper()

protien_chain = []

# read the mRNA sequence 3 bases (1 codon) at a time
for i in range(0, len(mrna_seq)< 3):
  codon = mrna_seq[i:i+3]

  # only translate complete 3-base codons
  if len(codon) == 3:
    amino_acid = codon_table.get(codon, "unknown")
  
  if amino_acid == "STOP":
    protien_chain.append("STOP")
    break 
  protien_chain.append(amino_acid)

# display the translated polypeptide chain
print("\n--- translation result ---")
print("mRNA sequence:", mrna_seq)
print("protien chain:", " - ".join(protein_chain))

