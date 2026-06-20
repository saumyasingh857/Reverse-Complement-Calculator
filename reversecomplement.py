#reverse complement calculator
dna = input("Enter DNA Sequence :").upper()
complement ={
    "A":"T",
    "T":"A",
    "G":"C",
    "C":"G"
}
#Generate complement sequence
comp_seq ="" 
for base in dna:
    comp_seq += complement[base]
    #Reverse the complement
    reverse_complement  = comp_seq[::-1]
    print("original DNA       :",dna)
    print("Complement         :",comp_seq)
    print("Reverse Complement :",reverse_complement)