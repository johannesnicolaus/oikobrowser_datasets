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
| 130 | assembly - Bar2 p4 | `Bar2_p4.fa` | 56.9 MB | Reference fasta track for Bar2_p4 (assembly) |
| 131 | assembly - Bar2 p4.fa | `Bar2_p4.fa.fai` | 2.8 KB | Reference fasta_index track for Bar2_p4 (assembly) |

### ATAC-seq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 188 | ATACseq - Tailbud REP2 | `Tailbud_REP2.bigWig` | 137.1 MB | Reference bigwig track for Bar2_p4 (ATACseq) |
| 189 | ATACseq - Testis REP2.mLb.clN | `Testis_REP2.mLb.clN.bigWig` | 98.3 MB | Reference bigwig track for Bar2_p4 (ATACseq) |
| 190 | ATACseq - Ovary REP2.mLb.clN | `Ovary_REP2.mLb.clN.bigWig` | 72.3 MB | Reference bigwig track for Bar2_p4 (ATACseq) |
| 191 | ATACseq - Testis REP1.mLb.clN | `Testis_REP1.mLb.clN.bigWig` | 125.5 MB | Reference bigwig track for Bar2_p4 (ATACseq) |
| 192 | ATACseq - Tailbud REP1 | `Tailbud_REP1.bigWig` | 120.8 MB | Reference bigwig track for Bar2_p4 (ATACseq) |
| 193 | ATACseq - Ovary REP1.mLb.clN | `Ovary_REP1.mLb.clN.bigWig` | 26.7 MB | Reference bigwig track for Bar2_p4 (ATACseq) |

### CAGE peaks (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 209 | CAGE peaks - consensus clusters no BARtoBAR | `consensus_clusters_no_BARtoBAR.bed` | 1.3 MB | Reference bed track for Bar2_p4 (CAGE peaks) |
| 210 | CAGE peaks - consensus clusters sl BARtoBAR | `consensus_clusters_sl_BARtoBAR.bed` | 421.0 KB | Reference bed track for Bar2_p4 (CAGE peaks) |

### CEs (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 176 | CEs - ce 50 48 oki | `ce__50__48_oki.bed` | 1.0 MB | Reference bed track for Bar2_p4 (CEs) |
| 177 | CEs - ce 50 45 osa | `ce__50__45_osa.bigWig` | 506.1 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 178 | CEs - ce 50 48 osa | `ce__50__48_osa.bigWig` | 482.3 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 179 | CEs - ce 50 45 osa | `ce__50__45_osa.bed` | 10.1 MB | Reference bed track for Bar2_p4 (CEs) |
| 180 | CEs - ce 50 35 osa | `ce__50__35_osa.bed` | 6.6 MB | Reference bed track for Bar2_p4 (CEs) |
| 181 | CEs - ce 50 35 oki | `ce__50__35_oki.bigWig` | 499.8 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 182 | CEs - ce 50 48 oki | `ce__50__48_oki.bigWig` | 396.6 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 183 | CEs - ce 50 45 oki | `ce__50__45_oki.bigWig` | 452.1 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 184 | CEs - ce 50 35 oki | `ce__50__35_oki.bed` | 8.8 MB | Reference bed track for Bar2_p4 (CEs) |
| 185 | CEs - ce 50 45 oki | `ce__50__45_oki.bed` | 3.7 MB | Reference bed track for Bar2_p4 (CEs) |
| 186 | CEs - ce 50 35 osa | `ce__50__35_osa.bigWig` | 487.1 KB | Reference bigwig track for Bar2_p4 (CEs) |
| 187 | CEs - ce 50 48 osa | `ce__50__48_osa.bed` | 6.9 MB | Reference bed track for Bar2_p4 (CEs) |

### ChIPseq (40)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 133 | ChIPseq - TB SMC1 XB | `TB_SMC1_XB.bigWig` | 37.4 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 134 | ChIPseq - TB Input A | `TB_Input_A.bigWig` | 86.7 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 135 | ChIPseq - TB H3K36me3 L | `TB_H3K36me3_L.bigWig` | 102.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 136 | ChIPseq - TB Input XD | `TB_Input_XD.bigWig` | 71.7 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 137 | ChIPseq - TB H3K27me3 A | `TB_H3K27me3_A.bigWig` | 73.1 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 138 | ChIPseq - TB Input O | `TB_Input_O.bigWig` | 33.0 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 139 | ChIPseq - TB Input C | `TB_Input_C.bigWig` | 44.9 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 140 | ChIPseq - TB H4ac H | `TB_H4ac_H.bigWig` | 75.9 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 141 | ChIPseq - TB H3K9me3 K | `TB_H3K9me3_K.bigWig` | 75.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 142 | ChIPseq - TB CTCF XE | `TB_CTCF_XE.bigWig` | 68.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 143 | ChIPseq - TB Input XB | `TB_Input_XB.bigWig` | 69.8 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 144 | ChIPseq - TB Lamin1 XD | `TB_Lamin1_XD.bigWig` | 44.0 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 145 | ChIPseq - TB RNAPII XC | `TB_RNAPII_XC.bigWig` | 74.2 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 146 | ChIPseq - TB H3K27ac A | `TB_H3K27ac_A.bigWig` | 79.7 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 147 | ChIPseq - TB H3K9me3 C | `TB_H3K9me3_C.bigWig` | 41.4 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 148 | ChIPseq - TB H3K4me3 B | `TB_H3K4me3_B.bigWig` | 39.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 149 | ChIPseq - TB H3K27ac B | `TB_H3K27ac_B_.bigWig` | 41.9 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 150 | ChIPseq - TB H3K36me3 H | `TB_H3K36me3_H.bigWig` | 90.7 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 151 | ChIPseq - TB Input XE | `TB_Input_XE.bigWig` | 37.2 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 152 | ChIPseq - TB H4ac K | `TB_H4ac_K.bigWig` | 74.8 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 153 | ChIPseq - TB Input L | `TB_Input_L.bigWig` | 47.9 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 154 | ChIPseq - TB H3K9me3 H | `TB_H3K9me3_H.bigWig` | 91.0 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 155 | ChIPseq - TB SMC1 XC | `TB_SMC1_XC.bigWig` | 42.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 156 | ChIPseq - TB CTCF XD | `TB_CTCF_XD.bigWig` | 72.6 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 157 | ChIPseq - TB SMC1 XA | `TB_SMC1_XA.bigWig` | 124.2 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 158 | ChIPseq - TB H3K4me1 H | `TB_H3K4me1_H.bigWig` | 79.0 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 159 | ChIPseq - TB H3K27me3 B | `TB_H3K27me3_B.bigWig` | 37.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 160 | ChIPseq - TB H3K36me3 O | `TB_H3K36me3_O.bigWig` | 145.7 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 161 | ChIPseq - TB H3K36me3 C | `TB_H3K36me3_C.bigWig` | 32.1 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 162 | ChIPseq - TB Input B | `TB_Input_B.bigWig` | 46.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 163 | ChIPseq - Testis Input L | `Testis_Input_L.bigWig` | 24.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 164 | ChIPseq - TB RNAPII XB | `TB_RNAPII_XB.bigWig` | 44.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 165 | ChIPseq - TB Input XC | `TB_Input_XC.bigWig` | 81.4 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 166 | ChIPseq - TB Lamin1 XE | `TB_Lamin1_XE.bigWig` | 11.3 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 167 | ChIPseq - TB H3K4me1 L | `TB_H3K4me1_L.bigWig` | 39.9 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 168 | ChIPseq - Testis CenH3 L | `Testis_CenH3_L.bigWig` | 36.8 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 169 | ChIPseq - TB Input H | `TB_Input_H.bigWig` | 79.6 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 170 | ChIPseq - TB H4ac C | `TB_H4ac_C.bigWig` | 33.4 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 171 | ChIPseq - TB Input XA | `TB_Input_XA.bigWig` | 71.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |
| 172 | ChIPseq - TB H3K4me3 A | `TB_H3K4me3_A.bigWig` | 73.5 MB | Reference bigwig track for Bar2_p4 (ChIPseq) |

### ChromHMM states (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 129 | ChromHMM states - chromhmm classified regions | `chromhmm classified regions.gff` | 3.3 MB | Reference gff3 track for Bar2_p4 (ChromHMM states) |

### conservation track (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 196 | conservation track - oiko 4 sp | `oiko_4_sp.bw` | 83.1 MB | Reference bigwig track for Bar2_p4 (conservation track) |

### Gene annotations (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 173 | annotation - Bar2 p4.AATAAA | `Bar2_p4.AATAAA.bed` | 5.0 MB | Reference bed track for Bar2_p4 (annotation) |
| 174 | annotation - Bar2 p4 v4.3.annotated | `Bar2_p4_v4.3.annotated.gff3` | 31.4 MB | Reference gff3 track for Bar2_p4 (annotation) |
| 175 | annotation - Bar2 p4 v4.3 | `Bar2_p4_v4.3.gff3` | 30.0 MB | Reference gff3 track for Bar2_p4 (annotation) |

### Gene annotations / Liftoff (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 203 | liftoff - norway to bar gene models polished | `norway_to_bar_gene_models_polished.gff3` | 49.0 MB | Reference gff3 track for Bar2_p4 (liftoff) |

### GRB and CNEs (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 204 | GRB and CNEs - bar CNEs 96 | `bar_CNEs_96.bed` | 230.0 KB | Reference bed track for Bar2_p4 (GRB and CNEs) |
| 205 | GRB and CNEs - bar CNEs 96 | `bar_CNEs_96.bigWig` | 363.9 KB | Reference bigwig track for Bar2_p4 (GRB and CNEs) |
| 206 | GRB and CNEs - bar grb | `bar_grb.gff3` | 10.9 KB | Reference gff3 track for Bar2_p4 (GRB and CNEs) |

### JASPAR 2024 urochordate footprints (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 194 | JASPAR 2024 urochordate footprints - bar tailbud unbound | `bar_tailbud_unbound.gff3` | 66.5 MB | Reference gff3 track for Bar2_p4 (JASPAR 2024 urochordate footprints) |
| 195 | JASPAR 2024 urochordate footprints - bar tailbud bound | `bar_tailbud_bound.gff3` | 5.2 MB | Reference gff3 track for Bar2_p4 (JASPAR 2024 urochordate footprints) |

### proteome alignment (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 207 | proteome alignment - Odio UP000001307 Bar2 p4.01.m2m aln | `Odio_UP000001307___Bar2_p4.01.m2m_aln.gff` | 16.4 MB | Reference gff3 track for Bar2_p4 (proteome alignment) |
| 208 | proteome alignment - Cint UP000008144 Bar2 p4.01.m2m aln | `Cint_UP000008144___Bar2_p4.01.m2m_aln.gff` | 9.2 MB | Reference gff3 track for Bar2_p4 (proteome alignment) |

### repeats (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 132 | repeats - Bar2 p4.Flye.repeats | `Bar2_p4.Flye.repeats.gff` | 3.8 MB | Reference gff3 track for Bar2_p4 (repeats) |

### RNA-seq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 197 | RNAseq - Barcelona tailbud REP2.forward | `Barcelona_tailbud_REP2.forward.bigWig` | 30.8 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
| 198 | RNAseq - Barcelona tailbud REP3.reverse | `Barcelona_tailbud_REP3.reverse.bigWig` | 33.1 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
| 199 | RNAseq - Barcelona tailbud REP2.reverse | `Barcelona_tailbud_REP2.reverse.bigWig` | 31.3 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
| 200 | RNAseq - Barcelona tailbud REP3.forward | `Barcelona_tailbud_REP3.forward.bigWig` | 32.7 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
| 201 | RNAseq - Barcelona tailbud REP1.forward | `Barcelona_tailbud_REP1.forward.bigWig` | 32.9 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
| 202 | RNAseq - Barcelona tailbud REP1.reverse | `Barcelona_tailbud_REP1.reverse.bigWig` | 33.3 MB | Reference bigwig track for Bar2_p4 (RNAseq) |
<!-- END GENERATED -->
