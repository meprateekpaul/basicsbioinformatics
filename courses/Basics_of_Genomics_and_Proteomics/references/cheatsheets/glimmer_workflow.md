# Cheat Sheet — GLIMMER3 (and Prodigal) Workflow

GLIMMER 3.02 · run from a folder whose path has **no spaces**.

```
# 1. training set: long, non-overlapping ORFs
long-orfs -n -t 1.15 genome.fasta run.longorfs
# 2. their sequences
extract -t genome.fasta run.longorfs > run.train
# 3. train the interpolated context model (both orientations)
build-icm -r run.icm < run.train
# 4. predict
glimmer3 -o50 -g110 -t30 genome.fasta run.icm run
```

| Option | Meaning |
|---|---|
| `long-orfs -n` | no overlapping ORFs in the training set |
| `long-orfs -t 1.15` | entropy-distance threshold for training ORFs |
| `build-icm -r` | use reverse orientation as well |
| `glimmer3 -o50` | maximum overlap between genes (bp) |
| `glimmer3 -g110` | minimum gene length (bp) |
| `glimmer3 -t30` | score threshold for calling a gene |

**Output `run.predict`:** `orfID start end frame score`; frame −1/−2/−3 = minus strand, where start > end.

**Prodigal 2.6.3** for comparison:
```
prodigal -i genome.fasta -f gff -o genome.gff            # single genome (self-trained)
prodigal -i short.fasta -p meta -f gff -o short.gff      # short sequences / metagenomes
```

**Evaluation** (stop codon + strand match): sensitivity = TP / reference; specificity (PPV) = TP / predicted.

| Data | Tool | Predicted | TP | Sens | Spec |
|---|---|---|---|---|---|
| lambda | GLIMMER | 64 | 59 | 0.831 | 0.922 |
| lambda | Prodigal -p meta | 62 | 62 | 0.873 | 1.000 |
| K-12 | GLIMMER | 4,397 | 4,055 | 0.945 | 0.922 |
| K-12 | Prodigal | 4,319 | 4,119 | 0.960 | 0.954 |
