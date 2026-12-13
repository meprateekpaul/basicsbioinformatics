# Cheat Sheet — BLAST+ Commands

BLAST+ 2.17.0. Database paths must not contain spaces.

| Program | Query → database |
|---|---|
| blastn | DNA → DNA |
| blastp | protein → protein |
| blastx | translated DNA → protein |
| tblastn | protein → translated DNA |
| tblastx | translated DNA → translated DNA |

```
makeblastdb -in proteins.fasta -dbtype prot -out mydb -parse_seqids
blastp -query q.fasta -db mydb -evalue 1e-5 -max_target_seqs 5 -num_threads 4 \
       -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen qcovs" \
       -out hits.tsv
blastn -query genomeA.fasta -subject genomeB.fasta -evalue 1e-50 -outfmt "6 qstart qend sstart send pident length evalue bitscore"
```

| Column | Meaning |
|---|---|
| pident | % identity over the aligned length |
| length | alignment length |
| evalue | expected chance hits this good in this database |
| bitscore | normalised score, comparable across databases |
| qcovs | % of the query covered by all HSPs to this subject |

**Best hit per query (pandas):** `df.sort_values("bitscore", ascending=False).drop_duplicates("qseqid")`  
**Reciprocal best hits:** `back = dict(zip(b.qseqid, b.sseqid)); rbh = a[[back.get(s) == q for q, s in zip(a.qseqid, a.sseqid)]]`  
**Course transfer rule:** identity ≥ 40 %, coverage ≥ 70 %, E ≤ 1e-10.
