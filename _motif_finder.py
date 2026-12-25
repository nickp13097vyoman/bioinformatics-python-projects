# Project 04: DNA Motif & Point Mutation  (SNP) Finder
# Biotech Concept: Restriction site/motif  searching and single nucleotide polymorphism (SNP) detection
# python concepts: loops, string slicing, indexing, lists

print("=== DNA motif & point mutation finder ===")

# ---- part 1: find all positions of a specific DNA motif ---
dna_seq = input("enter a DNA sequence (e.g., ATGGAATTCGCTGAATTC): ").upper()
motif = input("enter the motif/restriction site to search (e.g., GAATTC): ")

positions = []
motif_len = len(motif)

for i in range(len(dna_seq) - motif_len + 1):
  if dna_seq[i:i + motif_len] == motif:
    positions.append(i + 1) # +1 converts 0-based index to 1-based biological position

print("\n--- motif search results ---")
if len(positions) > 0:
  print("motif '" + motif + "' found", len(positions), "time(S) at position(S):", positions)
else:
  print("motif '" + motif + "' was not found in the sequence.")

# --- part 2: compare reference vs. sample DNA for point mutations ---
print("\n--- point mutation (SNP) detector ---")
ref_seq = input("enter refeerence (Normal) DNA sequence: ").upper()
sample_seq = input("enter sample (Patient) DNA sequence: ").upper()

if len(ref_seq) != len(sample_seq):
  print("error: sequences must be the same length for point mutatio comparison.")
else:
  mutations = []
  for index in range(len(ref_seq)):
    if ref_seq[index] != sample_seq[index]:
      mutation_info = "position " + str(index + 1) + ":" + ref_seq[index] + " -> " + sample_seq[index]
      mutations.append(mutation_info)

if ien(mutations) > 0::
  print("total point mutations detected:", len(mutatios))
  for m in mutations:
    print(" -", m)
else:
  print("no mutations found! sequences are 100% identical.")
