def read_fasta(file_path):
    sequences = {}
    current_seq_name = ""
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line.startswith('>'):
                current_seq_name = line[1:]
                sequences[current_seq_name] = ""
            else:
                sequences[current_seq_name] += line
    return sequences


# ← FONKSİYON DIŞINDA ÇALIŞMA BLOĞU
fasta_file = "insulin.fasta"
sequences = read_fasta(fasta_file)

for name, seq in sequences.items():
    print(f"Protein Adı: {name}")
    print(f"Dizi Uzunluğu: {len(seq)}")
    print(f"Amino Asit Dizisi:\n{seq}")
    
    # Her bir amino asit için frekans sayımı
    print("\nAmino Asit Frekansları:")
    frekanslar = {}
    for aa in seq:
        frekanslar[aa] = frekanslar.get(aa, 0) + 1
    for aa, count in sorted(frekanslar.items()):
        print(f"{aa}: {count}")
