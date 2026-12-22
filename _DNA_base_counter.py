# project 01: DNA base counter & GC content calculator
# biotech concept: nucleotide composition (A, T, G, C) and GC% for DNA stability
# python concepts: input(), .upper(), .count(), len(), round()

print("=== DNA sequence base counter & GC calculator ===")

# take DNA sequence input from user and convert to uppercase
dna_seq = input("enter a DNA sequence (A, T, G, C): ").upper()

# calculate total sequence length
total_length = len(dna_seq)

# count each nucleotide base 
count_a = dna_seq.count("A")
count_t = dna_seq.count("T")
count_g = dna_seq.count("G")
count_c = dna_seq.count("C")

# display nucleotide counts 
print("\n--- nucleotide count ---")
print("total bases:", total_length)
print("adenine (A):", count_a)
print("thymine (T):", count_t)
print("guanine (G):", count_g)
print("cytosine (C):", count_c)

# calculate and display  GC content percentage
if total_length > 0:
  gc_content = ((count_g + count_c) / total_length) * 100
  print("\nGC content:", round(gc_content, 2), "%")
else:
  print("\nError:Empty DNA sequence entered.") 
