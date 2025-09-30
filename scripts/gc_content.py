from pathlib import Path
from Bio import SeqIO
import pandas as pd
import matplotlib.pyplot as plt

def compute_metrics(fasta_path: Path):
    records = list(SeqIO.parse(str(fasta_path), "fasta"))
    rows = []
    for rec in records:
        seq = str(rec.seq).upper()
        length = len(seq)
        gc = (seq.count("G") + seq.count("C")) / length * 100 if length else 0
        rows.append({"id": rec.id, "length": length, "gc_percent": gc})

    return pd.DataFrame(rows)

def main():
    fasta_path = Path("data/example.fasta")
    df = compute_metrics(fasta_path)

    # save results
    Path("results").mkdir(exist_ok=True)
    df.to_csv("results/gc_metrics.csv", index=False)

    # plots
    df["length"].plot(kind="hist", bins=10, edgecolor="black")
    plt.title("Sequence Length Distribution")
    plt.xlabel("Length")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("results/length_distribution.png", dpi=150)
    plt.close()

    df.set_index("id")["gc_percent"].plot(kind="bar")
    plt.title("GC% per Sequence")
    plt.ylabel("GC%")
    plt.tight_layout()
    plt.savefig("results/gc_percent.png", dpi=150)
    plt.close()

    print(" Analysis complete. Results in 'results/' folder.")

if __name__ == "__main__":
    main()
