import streamlit as st

def clean_sequence(seq):
    seq = seq.upper().replace(" ", "").replace("\n", "")
    if not set(seq) <= set("ACGT"):
        raise ValueError("Sequence must contain only A, C, G, T")
    return seq

def count_nucleotides(seq):
    return {base: seq.count(base) for base in "ACGT"}

def gc_content(seq):
    counts = count_nucleotides(seq)
    return (counts["G"] + counts["C"]) / len(seq) * 100

def dna_to_rna(seq):
    return seq.replace("T", "U")

def reverse_complement(seq):
    pairs = {"A": "T", "T": "A", "G": "C", "C": "G"}
    return "".join(pairs[base] for base in reversed(seq))

def classify_by_gc(gc):
    # Demo thresholds only. Replace with real reference data.
    if gc < 40:
        return "Low GC"
    elif gc <= 60:
        return "Medium GC"
    return "High GC"

st.title("DNA Sequence Analyzer")
st.write("A, C, G, T எழுத்துகளை மட்டும் உள்ளிடுங்கள். / Enter only A, C, G, T.")

sequence = st.text_input("DNA sequence", placeholder="ATGCGT")

if sequence:
    try:
        seq = clean_sequence(sequence)
        gc = gc_content(seq)
        st.subheader("Results")
        st.write("**Counts:**", count_nucleotides(seq))
        st.write(f"**GC content:** {gc:.2f}%")
        st.write("**RNA:**", dna_to_rna(seq))
        st.write("**Reverse complement:**", reverse_complement(seq))
        st.write("**Category:**", classify_by_gc(gc))
    except ValueError as e:
        st.error(str(e))
