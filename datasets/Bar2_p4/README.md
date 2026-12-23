# Oikopleura dioica Barcelona (Bar2_p4)

Tracks on the Barcelona *Oikopleura dioica* assembly, registered on OikoBrowser as `Bar2_p4`.

What the file names say (sample sources, accessions and processing are not recorded on OikoBrowser yet):

- **ChIPseq**: histone marks (H3K4me1, H3K4me3, H3K9me3, H3K27ac, H3K27me3, H3K36me3, H4ac), CTCF, SMC1, Lamin1, RNAPII and matching inputs labelled `TB`; CenH3 and its input in testis. The trailing letters (`A`, `XB`, ...) are not explained on OikoBrowser.
- **ATAC-seq**: tailbud, ovary and testis, two replicates each.
- **RNA-seq**: tailbud, three replicates, with separate `forward` and `reverse` strand signal.
- **ChromHMM states**: classified regions.
- **CAGE peaks**: consensus clusters, `sl` and `no` sets.
- **Gene annotations**: `Bar2_p4_v4.3` (plain and annotated), an AATAAA motif track, and gene models lifted over from Norway.
- **Comparative tracks**: `CEs` against `oki` and `osa`, GRBs and CNEs, a conservation track (`oiko_4_sp`), and alignments of proteomes UP000001307 (`Odio`) and UP000008144 (`Cint`).
- **JASPAR 2024 urochordate footprints**: bound and unbound sites in tailbud.

The text above the generated markers is hand-written; the tables below are refreshed from OikoBrowser with `oiko.py catalog`.

<!-- BEGIN GENERATED: oiko.py catalog -->
82 datasets, 3.7 GB.

### assembly (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 130 | assembly - Bar2 p4 | `Bar2_p4.fa` | 56.9 MB | Genome assembly: Bar2_p4 genome, Oikopleura dioica. |
| 131 | assembly - Bar2 p4.fa | `Bar2_p4.fa.fai` | 2.8 KB | FASTA index (.fai) of the Bar2_p4 genome. |

### ATAC-seq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 188 | ATACseq - Tailbud REP2 | `Tailbud_REP2.bigWig` | 137.1 MB | ATAC-seq signal of tailbud, replicate 2, on the Bar2_p4 genome. |
| 189 | ATACseq - Testis REP2.mLb.clN | `Testis_REP2.mLb.clN.bigWig` | 98.3 MB | ATAC-seq signal of testis, replicate 2, on the Bar2_p4 genome. nf-core/atacseq 2.1dev. |
| 190 | ATACseq - Ovary REP2.mLb.clN | `Ovary_REP2.mLb.clN.bigWig` | 72.3 MB | ATAC-seq signal of ovary, replicate 2, on the Bar2_p4 genome. nf-core/atacseq 2.1dev. |
| 191 | ATACseq - Testis REP1.mLb.clN | `Testis_REP1.mLb.clN.bigWig` | 125.5 MB | ATAC-seq signal of testis, replicate 1, on the Bar2_p4 genome. nf-core/atacseq 2.1dev. |
| 192 | ATACseq - Tailbud REP1 | `Tailbud_REP1.bigWig` | 120.8 MB | ATAC-seq signal of tailbud, replicate 1, on the Bar2_p4 genome. |
| 193 | ATACseq - Ovary REP1.mLb.clN | `Ovary_REP1.mLb.clN.bigWig` | 26.7 MB | ATAC-seq signal of ovary, replicate 1, on the Bar2_p4 genome. nf-core/atacseq 2.1dev. |

### CAGE peaks (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 209 | CAGE peaks - consensus clusters no BARtoBAR | `consensus_clusters_no_BARtoBAR.bed` | 1.3 MB | CAGE consensus clusters of non-trans-spliced transcripts on the Bar2_p4 genome. Earlier set. |
| 210 | CAGE peaks - consensus clusters sl BARtoBAR | `consensus_clusters_sl_BARtoBAR.bed` | 421.0 KB | CAGE consensus clusters of trans-spliced (SL) transcripts on the Bar2_p4 genome. Earlier set. |

### CEs (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 176 | CEs - ce 50 48 oki | `ce__50__48_oki.bed` | 1.0 MB | Regions of conserved elements between Bar2_p4 and I69: at least 48 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 177 | CEs - ce 50 45 osa | `ce__50__45_osa.bigWig` | 506.1 KB | Signal of conserved elements between Bar2_p4 and Osaka lineage: at least 45 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 178 | CEs - ce 50 48 osa | `ce__50__48_osa.bigWig` | 482.3 KB | Signal of conserved elements between Bar2_p4 and Osaka lineage: at least 48 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 179 | CEs - ce 50 45 osa | `ce__50__45_osa.bed` | 10.1 MB | Regions of conserved elements between Bar2_p4 and Osaka lineage: at least 45 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 180 | CEs - ce 50 35 osa | `ce__50__35_osa.bed` | 6.6 MB | Regions of conserved elements between Bar2_p4 and Osaka lineage: at least 35 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 181 | CEs - ce 50 35 oki | `ce__50__35_oki.bigWig` | 499.8 KB | Signal of conserved elements between Bar2_p4 and I69: at least 35 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 182 | CEs - ce 50 48 oki | `ce__50__48_oki.bigWig` | 396.6 KB | Signal of conserved elements between Bar2_p4 and I69: at least 48 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 183 | CEs - ce 50 45 oki | `ce__50__45_oki.bigWig` | 452.1 KB | Signal of conserved elements between Bar2_p4 and I69: at least 45 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 184 | CEs - ce 50 35 oki | `ce__50__35_oki.bed` | 8.8 MB | Regions of conserved elements between Bar2_p4 and I69: at least 35 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 185 | CEs - ce 50 45 oki | `ce__50__45_oki.bed` | 3.7 MB | Regions of conserved elements between Bar2_p4 and I69: at least 45 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 186 | CEs - ce 50 35 osa | `ce__50__35_osa.bigWig` | 487.1 KB | Signal of conserved elements between Bar2_p4 and Osaka lineage: at least 35 identical positions in 50 bp windows. On the Bar2_p4 genome. |
| 187 | CEs - ce 50 48 osa | `ce__50__48_osa.bed` | 6.9 MB | Regions of conserved elements between Bar2_p4 and Osaka lineage: at least 48 identical positions in 50 bp windows. On the Bar2_p4 genome. |

### ChIPseq (40)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 133 | ChIPseq - TB SMC1 XB | `TB_SMC1_XB.bigWig` | 37.4 MB | ChIP-seq signal of SMC1 in tailbud, library XB, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 134 | ChIPseq - TB Input A | `TB_Input_A.bigWig` | 86.7 MB | ChIP-seq input control in tailbud, library A, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 135 | ChIPseq - TB H3K36me3 L | `TB_H3K36me3_L.bigWig` | 102.3 MB | ChIP-seq signal of H3K36me3 in tailbud, library L, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 136 | ChIPseq - TB Input XD | `TB_Input_XD.bigWig` | 71.7 MB | ChIP-seq input control in tailbud, library XD, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 137 | ChIPseq - TB H3K27me3 A | `TB_H3K27me3_A.bigWig` | 73.1 MB | ChIP-seq signal of H3K27me3 in tailbud, library A, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 138 | ChIPseq - TB Input O | `TB_Input_O.bigWig` | 33.0 MB | ChIP-seq input control in tailbud, library O, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 139 | ChIPseq - TB Input C | `TB_Input_C.bigWig` | 44.9 MB | ChIP-seq input control in tailbud, library C, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 140 | ChIPseq - TB H4ac H | `TB_H4ac_H.bigWig` | 75.9 MB | ChIP-seq signal of H4ac in tailbud, library H, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 141 | ChIPseq - TB H3K9me3 K | `TB_H3K9me3_K.bigWig` | 75.5 MB | ChIP-seq signal of H3K9me3 in tailbud, library K, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 142 | ChIPseq - TB CTCF XE | `TB_CTCF_XE.bigWig` | 68.5 MB | ChIP-seq signal of CTCF in tailbud, library XE, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 143 | ChIPseq - TB Input XB | `TB_Input_XB.bigWig` | 69.8 MB | ChIP-seq input control in tailbud, library XB, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 144 | ChIPseq - TB Lamin1 XD | `TB_Lamin1_XD.bigWig` | 44.0 MB | ChIP-seq signal of Lamin1 in tailbud, library XD, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 145 | ChIPseq - TB RNAPII XC | `TB_RNAPII_XC.bigWig` | 74.2 MB | ChIP-seq signal of RNAPII in tailbud, library XC, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 146 | ChIPseq - TB H3K27ac A | `TB_H3K27ac_A.bigWig` | 79.7 MB | ChIP-seq signal of H3K27ac in tailbud, library A, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 147 | ChIPseq - TB H3K9me3 C | `TB_H3K9me3_C.bigWig` | 41.4 MB | ChIP-seq signal of H3K9me3 in tailbud, library C, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 148 | ChIPseq - TB H3K4me3 B | `TB_H3K4me3_B.bigWig` | 39.5 MB | ChIP-seq signal of H3K4me3 in tailbud, library B, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 149 | ChIPseq - TB H3K27ac B | `TB_H3K27ac_B_.bigWig` | 41.9 MB | ChIP-seq signal of H3K27ac in tailbud, library B, on the Bar2_p4 genome. |
| 150 | ChIPseq - TB H3K36me3 H | `TB_H3K36me3_H.bigWig` | 90.7 MB | ChIP-seq signal of H3K36me3 in tailbud, library H, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 151 | ChIPseq - TB Input XE | `TB_Input_XE.bigWig` | 37.2 MB | ChIP-seq input control in tailbud, library XE, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 152 | ChIPseq - TB H4ac K | `TB_H4ac_K.bigWig` | 74.8 MB | ChIP-seq signal of H4ac in tailbud, library K, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 153 | ChIPseq - TB Input L | `TB_Input_L.bigWig` | 47.9 MB | ChIP-seq input control in tailbud, library L, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 154 | ChIPseq - TB H3K9me3 H | `TB_H3K9me3_H.bigWig` | 91.0 MB | ChIP-seq signal of H3K9me3 in tailbud, library H, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 155 | ChIPseq - TB SMC1 XC | `TB_SMC1_XC.bigWig` | 42.3 MB | ChIP-seq signal of SMC1 in tailbud, library XC, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 156 | ChIPseq - TB CTCF XD | `TB_CTCF_XD.bigWig` | 72.6 MB | ChIP-seq signal of CTCF in tailbud, library XD, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 157 | ChIPseq - TB SMC1 XA | `TB_SMC1_XA.bigWig` | 124.2 MB | ChIP-seq signal of SMC1 in tailbud, library XA, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 158 | ChIPseq - TB H3K4me1 H | `TB_H3K4me1_H.bigWig` | 79.0 MB | ChIP-seq signal of H3K4me1 in tailbud, library H, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 159 | ChIPseq - TB H3K27me3 B | `TB_H3K27me3_B.bigWig` | 37.3 MB | ChIP-seq signal of H3K27me3 in tailbud, library B, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 160 | ChIPseq - TB H3K36me3 O | `TB_H3K36me3_O.bigWig` | 145.7 MB | ChIP-seq signal of H3K36me3 in tailbud, library O, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 161 | ChIPseq - TB H3K36me3 C | `TB_H3K36me3_C.bigWig` | 32.1 MB | ChIP-seq signal of H3K36me3 in tailbud, library C, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 162 | ChIPseq - TB Input B | `TB_Input_B.bigWig` | 46.3 MB | ChIP-seq input control in tailbud, library B, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 163 | ChIPseq - Testis Input L | `Testis_Input_L.bigWig` | 24.5 MB | ChIP-seq input control in testis, library L, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 164 | ChIPseq - TB RNAPII XB | `TB_RNAPII_XB.bigWig` | 44.3 MB | ChIP-seq signal of RNAPII in tailbud, library XB, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 165 | ChIPseq - TB Input XC | `TB_Input_XC.bigWig` | 81.4 MB | ChIP-seq input control in tailbud, library XC, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 166 | ChIPseq - TB Lamin1 XE | `TB_Lamin1_XE.bigWig` | 11.3 MB | ChIP-seq signal of Lamin1 in tailbud, library XE, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 167 | ChIPseq - TB H3K4me1 L | `TB_H3K4me1_L.bigWig` | 39.9 MB | ChIP-seq signal of H3K4me1 in tailbud, library L, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 168 | ChIPseq - Testis CenH3 L | `Testis_CenH3_L.bigWig` | 36.8 MB | ChIP-seq signal of CenH3 in testis, library L, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 169 | ChIPseq - TB Input H | `TB_Input_H.bigWig` | 79.6 MB | ChIP-seq input control in tailbud, library H, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 170 | ChIPseq - TB H4ac C | `TB_H4ac_C.bigWig` | 33.4 MB | ChIP-seq signal of H4ac in tailbud, library C, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 171 | ChIPseq - TB Input XA | `TB_Input_XA.bigWig` | 71.5 MB | ChIP-seq input control in tailbud, library XA, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |
| 172 | ChIPseq - TB H3K4me3 A | `TB_H3K4me3_A.bigWig` | 73.5 MB | ChIP-seq signal of H3K4me3 in tailbud, library A, on the Bar2_p4 genome. nf-core/chipseq 2.0.0. |

### ChromHMM states (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 129 | ChromHMM states - chromhmm classified regions | `chromhmm classified regions.gff` | 3.3 MB | Chromatin states from ChromHMM on the Bar2_p4 genome. |

### conservation track (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 196 | conservation track - oiko 4 sp | `oiko_4_sp.bw` | 83.1 MB | Conservation score across 4 Oikopleura genomes, on the Bar2_p4 genome. |

### Gene annotations (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 173 | annotation - Bar2 p4.AATAAA | `Bar2_p4.AATAAA.bed` | 5.0 MB | Positions of the polyadenylation signal AATAAA on the Bar2_p4 genome. |
| 174 | annotation - Bar2 p4 v4.3.annotated | `Bar2_p4_v4.3.annotated.gff3` | 31.4 MB | Reference gene annotation v4.3 of the Bar2_p4 genome, with orthogroups and function names. 15,927 genes. |
| 175 | annotation - Bar2 p4 v4.3 | `Bar2_p4_v4.3.gff3` | 30.0 MB | Reference gene annotation v4.3 of the Bar2_p4 genome, without function names. 15,927 genes. |

### Gene annotations / Liftoff (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 203 | liftoff - norway to bar gene models polished | `norway_to_bar_gene_models_polished.gff3` | 49.0 MB | Gene models of the Norwegian reference moved to the Bar2_p4 genome with Liftoff. |

### GRB and CNEs (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 204 | GRB and CNEs - bar CNEs 96 | `bar_CNEs_96.bed` | 230.0 KB | Conserved noncoding elements (CNEs) at 96 % identity between Oikopleura dioica lineages, overlapping coding sequence by less than 25 bp. On the Bar2_p4 genome. |
| 205 | GRB and CNEs - bar CNEs 96 | `bar_CNEs_96.bigWig` | 363.9 KB | Density of conserved noncoding elements (CNEs) at 96 % identity between Oikopleura dioica lineages, overlapping coding sequence by less than 25 bp. 1 kb tiles, smoothed, on the Bar2_p4 genome. |
| 206 | GRB and CNEs - bar grb | `bar_grb.gff3` | 10.9 KB | 100 genomic regulatory blocks (GRBs): regions of high CNE density found on I69 with a hidden Markov model, shown at their matching positions on Bar2_p4. Version of 30 May 2025. |

### JASPAR 2024 urochordate footprints (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 194 | JASPAR 2024 urochordate footprints - bar tailbud unbound | `bar_tailbud_unbound.gff3` | 66.5 MB | Transcription factor motifs (JASPAR 2024, urochordates) classed as unbound in tailbud from ATAC-seq footprints, on the Bar2_p4 genome. |
| 195 | JASPAR 2024 urochordate footprints - bar tailbud bound | `bar_tailbud_bound.gff3` | 5.2 MB | Transcription factor motifs (JASPAR 2024, urochordates) classed as bound in tailbud from ATAC-seq footprints, on the Bar2_p4 genome. |

### proteome alignment (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 207 | proteome alignment - Odio UP000001307 Bar2 p4.01.m2m aln | `Odio_UP000001307___Bar2_p4.01.m2m_aln.gff` | 16.4 MB | Alignment of the Oikopleura dioica UniProt proteome (UP000001307) to the Bar2_p4 genome. |
| 208 | proteome alignment - Cint UP000008144 Bar2 p4.01.m2m aln | `Cint_UP000008144___Bar2_p4.01.m2m_aln.gff` | 9.2 MB | Alignment of the Ciona intestinalis UniProt proteome (UP000008144) to the Bar2_p4 genome. |

### repeats (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 132 | repeats - Bar2 p4.Flye.repeats | `Bar2_p4.Flye.repeats.gff` | 3.8 MB | Repeats on the Bar2_p4 genome. |

### RNA-seq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 197 | RNAseq - Barcelona tailbud REP2.forward | `Barcelona_tailbud_REP2.forward.bigWig` | 30.8 MB | RNA-seq signal of tailbud, replicate 2, forward strand, on the Bar2_p4 genome. |
| 198 | RNAseq - Barcelona tailbud REP3.reverse | `Barcelona_tailbud_REP3.reverse.bigWig` | 33.1 MB | RNA-seq signal of tailbud, replicate 3, reverse strand, on the Bar2_p4 genome. |
| 199 | RNAseq - Barcelona tailbud REP2.reverse | `Barcelona_tailbud_REP2.reverse.bigWig` | 31.3 MB | RNA-seq signal of tailbud, replicate 2, reverse strand, on the Bar2_p4 genome. |
| 200 | RNAseq - Barcelona tailbud REP3.forward | `Barcelona_tailbud_REP3.forward.bigWig` | 32.7 MB | RNA-seq signal of tailbud, replicate 3, forward strand, on the Bar2_p4 genome. |
| 201 | RNAseq - Barcelona tailbud REP1.forward | `Barcelona_tailbud_REP1.forward.bigWig` | 32.9 MB | RNA-seq signal of tailbud, replicate 1, forward strand, on the Bar2_p4 genome. |
| 202 | RNAseq - Barcelona tailbud REP1.reverse | `Barcelona_tailbud_REP1.reverse.bigWig` | 33.3 MB | RNA-seq signal of tailbud, replicate 1, reverse strand, on the Bar2_p4 genome. |
<!-- END GENERATED -->
