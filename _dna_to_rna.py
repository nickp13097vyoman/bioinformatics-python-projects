# project 02: DNA to mRNA transcription & complementary strand generator
# biotech concepts: transcription (T -> U) and watson-crick base pairing (A-T, G-C)
# python concepts: .upper(), .replace(), for loop, if-elif-else

print("=== DNA transcription & complementary strand tool ===")

# get DNA sequence from user
dna_seq = input("enter a DNA  coding sequence (A, T, G, C): ").upper()

# 1. transcription: convert DNA coding strand to mRNA (replace T with U)
mrna_seq = dna_seq.replace("T", "U")

# 2. complementary DNA strand: pair A<->T and G<->C
complementary_dna = ""

for base in dna_seq:
  if base == "A":
    complementary_dna += "T"
  elif base == "T":
    complementary_dna += "A"
  elif base == "G":
    complementary_dna += "C"
  elif base == "C":
    complementary_dna += "G"
  else:
    complementary_dna += "?"

# display results
print("\n--- results ---")
print("original DNA (5'->3'):", dna_seq)
print("complementary DNA (3'->5'):", complementary_dna)
print("transcribed mRNA (5'->3'):", mrna_seq)
  
