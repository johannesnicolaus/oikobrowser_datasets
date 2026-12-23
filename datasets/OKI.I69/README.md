# Oikopleura dioica Okinawa (OKI2018_I69)

Tracks on the Okinawa *Oikopleura dioica* assembly, registered on OikoBrowser as `OKI.I69`.

What the file names say (sample sources, accessions and processing are not recorded on OikoBrowser yet):

- **RNA-seq**: egg, 32-cell, tailbud, hatchling, heartbeat and tailshift, in replicates, with separate `forward` and `reverse` strand signal. **merged RNAseq** has one track per stage.
- **ATAC-seq**: tailbud, hatchling and heartbeat, in replicates.
- **CUT and Tag**: H3K4me3, H3K27ac and H3K27me3, in replicates, labelled `TB`.
- **CAGE peaks**: consensus clusters, `sl` and `no` sets.
- **Gene annotations**: `OKI.I69_v2.3` (plain and annotated), known genes from the literature, an AATAAA motif track, and gene models lifted over from Norway.
- **Comparative tracks**: `CEs` against `bar` and `osa`, GRBs and CNEs, a conservation track (`oiko_4_sp`), and alignments of proteomes UP000001307 (`Odio`) and UP000008144 (`Cint`).
- **JASPAR 2024 urochordate footprints**: bound and unbound sites in tailbud.

The text above the generated markers is hand-written; the tables below are refreshed from OikoBrowser with `oiko.py catalog`.

<!-- BEGIN GENERATED: oiko.py catalog -->
128 datasets, 3.7 GB.

### assembly (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 1 | assembly - OKI.I69 | `OKI.I69.fa` | 65.6 MB | Reference fasta track for OKI.I69 (assembly) |
| 2 | assembly - OKI.I69.fa | `OKI.I69.fa.fai` | 543 B | Reference fasta_index track for OKI.I69 (assembly) |

### ATAC-seq (10)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 20 | ATACseq - Okinawa heartbeat REP1.mLb.clN | `Okinawa_heartbeat_REP1.mLb.clN.bigWig` | 76.7 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 21 | ATACseq - Okinawa heartbeat REP2.mLb.clN | `Okinawa_heartbeat_REP2.mLb.clN.bigWig` | 49.0 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 22 | ATACseq - Okinawa tailbud REP3.mLb.clN | `Okinawa_tailbud_REP3.mLb.clN.bigWig` | 41.8 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 23 | ATACseq - Okinawa tailbud REP4.mLb.clN | `Okinawa_tailbud_REP4.mLb.clN.bigWig` | 23.8 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 24 | ATACseq - Okinawa hatchling REP1.mLb.clN | `Okinawa_hatchling_REP1.mLb.clN.bigWig` | 48.2 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 25 | ATACseq - Okinawa tailbud REP2.mLb.clN | `Okinawa_tailbud_REP2.mLb.clN.bigWig` | 26.2 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 26 | ATACseq - Okinawa hatchling REP2.mLb.clN | `Okinawa_hatchling_REP2.mLb.clN.bigWig` | 84.1 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 27 | ATACseq - Okinawa hatchling REP3.mLb.clN | `Okinawa_hatchling_REP3.mLb.clN.bigWig` | 81.7 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 28 | ATACseq - Okinawa tailbud REP1.mLb.clN | `Okinawa_tailbud_REP1.mLb.clN.bigWig` | 43.0 MB | Reference bigwig track for OKI.I69 (ATACseq) |
| 29 | ATACseq - Okinawa hatchling REP4.mLb.clN | `Okinawa_hatchling_REP4.mLb.clN.bigWig` | 44.9 MB | Reference bigwig track for OKI.I69 (ATACseq) |

### CAGE peaks (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 121 | CAGE peaks - consensus clusters no OKItoOKI | `consensus_clusters_no_OKItoOKI.bed` | 818.3 KB | Reference bed track for OKI.I69 (CAGE peaks) |
| 122 | CAGE peaks - consensus clusters sl OKItoOKI | `consensus_clusters_sl_OKItoOKI.bed` | 416.8 KB | Reference bed track for OKI.I69 (CAGE peaks) |

### CEs (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 8 | CEs - ce 50 45 bar | `ce__50__45_bar.bigWig` | 480.0 KB | Reference bigwig track for OKI.I69 (CEs) |
| 9 | CEs - ce 50 48 bar | `ce__50__48_bar.bed` | 1.0 MB | Reference bed track for OKI.I69 (CEs) |
| 10 | CEs - ce 50 48 bar | `ce__50__48_bar.bigWig` | 421.5 KB | Reference bigwig track for OKI.I69 (CEs) |
| 11 | CEs - ce 50 45 osa | `ce__50__45_osa.bigWig` | 480.4 KB | Reference bigwig track for OKI.I69 (CEs) |
| 12 | CEs - ce 50 48 osa | `ce__50__48_osa.bigWig` | 422.9 KB | Reference bigwig track for OKI.I69 (CEs) |
| 13 | CEs - ce 50 45 osa | `ce__50__45_osa.bed` | 3.7 MB | Reference bed track for OKI.I69 (CEs) |
| 14 | CEs - ce 50 35 osa | `ce__50__35_osa.bed` | 9.1 MB | Reference bed track for OKI.I69 (CEs) |
| 15 | CEs - ce 50 35 bar | `ce__50__35_bar.bed` | 8.9 MB | Reference bed track for OKI.I69 (CEs) |
| 16 | CEs - ce 50 45 bar | `ce__50__45_bar.bed` | 3.7 MB | Reference bed track for OKI.I69 (CEs) |
| 17 | CEs - ce 50 35 osa | `ce__50__35_osa.bigWig` | 531.5 KB | Reference bigwig track for OKI.I69 (CEs) |
| 18 | CEs - ce 50 48 osa | `ce__50__48_osa.bed` | 1.1 MB | Reference bed track for OKI.I69 (CEs) |
| 19 | CEs - ce 50 35 bar | `ce__50__35_bar.bigWig` | 530.0 KB | Reference bigwig track for OKI.I69 (CEs) |

### conservation track (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 32 | conservation track - oiko 4 sp | `oiko_4_sp.bw` | 85.7 MB | Reference bigwig track for OKI.I69 (conservation track) |

### CUT and Tag (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 104 | CUT and Tag - TB H3K4me3 R2 | `TB_H3K4me3_R2.bigWig` | 491.0 KB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 105 | CUT and Tag - TB H3K27ac R2 | `TB_H3K27ac_R2.bigWig` | 1.2 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 106 | CUT and Tag - TB H3K4me3 R4 | `TB_H3K4me3_R4.bigWig` | 1.5 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 107 | CUT and Tag - TB H3K27ac R4 | `TB_H3K27ac_R4.bigWig` | 1.7 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 108 | CUT and Tag - TB H3K27me3 R2 | `TB_H3K27me3_R2.bigWig` | 1.4 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 109 | CUT and Tag - TB H3K4me3 R3 | `TB_H3K4me3_R3.bigWig` | 486.0 KB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 110 | CUT and Tag - TB H3K27ac R1 | `TB_H3K27ac_R1.bigWig` | 2.9 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 111 | CUT and Tag - TB H3K27ac R3 | `TB_H3K27ac_R3.bigWig` | 639.6 KB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 112 | CUT and Tag - TB H3K4me3 R1 | `TB_H3K4me3_R1.bigWig` | 1.4 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 113 | CUT and Tag - TB H3K27me3 R1 | `TB_H3K27me3_R1.bigWig` | 2.6 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 114 | CUT and Tag - TB H3K27me3 R3 | `TB_H3K27me3_R3.bigWig` | 867.9 KB | Reference bigwig track for OKI.I69 (CUT and Tag) |
| 115 | CUT and Tag - TB H3K27ac R5 | `TB_H3K27ac_R5.bigWig` | 1.2 MB | Reference bigwig track for OKI.I69 (CUT and Tag) |

### Gene annotations (4)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 4 | annotation - Knowngenesfromtheliterature | `Knowngenesfromtheliterature.gff` | 188.7 KB | Reference gff3 track for OKI.I69 (annotation) |
| 5 | annotation - OKI.I69 v2.3 | `OKI.I69_v2.3.gff3` | 33.7 MB | Reference gff3 track for OKI.I69 (annotation) |
| 6 | annotation - OKI2018 I69 1.0.AATAAA | `OKI2018_I69_1.0.AATAAA.bed` | 4.9 MB | Reference bed track for OKI.I69 (annotation) |
| 7 | annotation - OKI.I69 v2.3.annotated | `OKI.I69_v2.3.annotated.gff3` | 35.1 MB | Reference gff3 track for OKI.I69 (annotation) |

### Gene annotations / Liftoff (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 103 | liftoff - norway to oki gene models polished | `norway_to_oki_gene_models_polished.gff3` | 29.0 MB | Reference gff3 track for OKI.I69 (liftoff) |

### GRB and CNEs (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 116 | GRB and CNEs - oki grb | `oki_grb.gff3` | 13.3 KB | Reference gff3 track for OKI.I69 (GRB and CNEs) |
| 117 | GRB and CNEs - oki CNEs 96 | `oki_CNEs_96.bed` | 211.4 KB | Reference bed track for OKI.I69 (GRB and CNEs) |
| 118 | GRB and CNEs - oki CNEs 96 | `oki_CNEs_96.bigWig` | 392.4 KB | Reference bigwig track for OKI.I69 (GRB and CNEs) |

### JASPAR 2024 urochordate footprints (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 30 | JASPAR 2024 urochordate footprints - oki tailbud unbound | `oki_tailbud_unbound.gff3` | 33.4 MB | Reference gff3 track for OKI.I69 (JASPAR 2024 urochordate footprints) |
| 31 | JASPAR 2024 urochordate footprints - oki tailbud bound | `oki_tailbud_bound.gff3` | 2.9 MB | Reference gff3 track for OKI.I69 (JASPAR 2024 urochordate footprints) |

### merged RNAseq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 123 | merged RNAseq - 6 tailshift | `6_tailshift.bigWig` | 154.1 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |
| 124 | merged RNAseq - 2 32cell | `2_32cell.bigWig` | 78.9 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |
| 125 | merged RNAseq - 4 hatchling | `4_hatchling.bigWig` | 118.1 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |
| 126 | merged RNAseq - 1 egg | `1_egg.bigWig` | 78.9 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |
| 127 | merged RNAseq - 3 tailbud | `3_tailbud.bigWig` | 100.1 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |
| 128 | merged RNAseq - 5 heartbeat | `5_heartbeat.bigWig` | 151.7 MB | Reference bigwig track for OKI.I69 (merged RNAseq) |

### proteome alignment (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 119 | proteome alignment - Odio UP000001307 OKI2018 I69 1.0.01.m2m aln | `Odio_UP000001307___OKI2018_I69_1.0.01.m2m_aln.gff` | 17.5 MB | Reference gff3 track for OKI.I69 (proteome alignment) |
| 120 | proteome alignment - Cint UP000008144 OKI2018 I69 1.0.01.m2m aln | `Cint_UP000008144___OKI2018_I69_1.0.01.m2m_aln.gff` | 9.6 MB | Reference gff3 track for OKI.I69 (proteome alignment) |

### repeats (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 3 | repeats - OKI2018 I69.repeats | `OKI2018_I69.repeats.gff` | 4.2 MB | Reference gff3 track for OKI.I69 (repeats) |

### RNA-seq (70)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 33 | RNAseq - Okinawa tailbud REP5.forward | `Okinawa_tailbud_REP5.forward.bigWig` | 32.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 34 | RNAseq - Okinawa 32cell REP1.forward | `Okinawa_32cell_REP1.forward.bigWig` | 22.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 35 | RNAseq - Okinawa egg REP3.forward | `Okinawa_egg_REP3.forward.bigWig` | 29.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 36 | RNAseq - Okinawa egg REP2.reverse | `Okinawa_egg_REP2.reverse.bigWig` | 20.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 37 | RNAseq - Okinawa tailbud REP4.reverse | `Okinawa_tailbud_REP4.reverse.bigWig` | 36.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 38 | RNAseq - Okinawa tailshift REP6.reverse | `Okinawa_tailshift_REP6.reverse.bigWig` | 39.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 39 | RNAseq - Okinawa hatchling REP1.reverse | `Okinawa_hatchling_REP1.reverse.bigWig` | 36.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 40 | RNAseq - Okinawa tailbud REP3.reverse | `Okinawa_tailbud_REP3.reverse.bigWig` | 35.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 41 | RNAseq - Okinawa egg REP5.reverse | `Okinawa_egg_REP5.reverse.bigWig` | 28.6 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 42 | RNAseq - Okinawa egg REP4.forward | `Okinawa_egg_REP4.forward.bigWig` | 28.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 43 | RNAseq - Okinawa 32cell REP6.forward | `Okinawa_32cell_REP6.forward.bigWig` | 17.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 44 | RNAseq - Okinawa tailbud REP2.forward | `Okinawa_tailbud_REP2.forward.bigWig` | 5.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 45 | RNAseq - Okinawa hatchling REP6.reverse | `Okinawa_hatchling_REP6.reverse.bigWig` | 24.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 46 | RNAseq - Okinawa tailshift REP1.reverse | `Okinawa_tailshift_REP1.reverse.bigWig` | 32.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 47 | RNAseq - Okinawa hatchling REP6.forward | `Okinawa_hatchling_REP6.forward.bigWig` | 24.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 48 | RNAseq - Okinawa tailshift REP1.forward | `Okinawa_tailshift_REP1.forward.bigWig` | 32.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 49 | RNAseq - Okinawa tailbud REP3.forward | `Okinawa_tailbud_REP3.forward.bigWig` | 35.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 50 | RNAseq - Okinawa egg REP5.forward | `Okinawa_egg_REP5.forward.bigWig` | 27.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 51 | RNAseq - Okinawa egg REP4.reverse | `Okinawa_egg_REP4.reverse.bigWig` | 29.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 52 | RNAseq - Okinawa 32cell REP6.reverse | `Okinawa_32cell_REP6.reverse.bigWig` | 18.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 53 | RNAseq - Okinawa tailbud REP2.reverse | `Okinawa_tailbud_REP2.reverse.bigWig` | 5.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 54 | RNAseq - Okinawa tailshift REP6.forward | `Okinawa_tailshift_REP6.forward.bigWig` | 39.6 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 55 | RNAseq - Okinawa hatchling REP1.forward | `Okinawa_hatchling_REP1.forward.bigWig` | 36.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 56 | RNAseq - Okinawa tailbud REP5.reverse | `Okinawa_tailbud_REP5.reverse.bigWig` | 33.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 57 | RNAseq - Okinawa 32cell REP1.reverse | `Okinawa_32cell_REP1.reverse.bigWig` | 22.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 58 | RNAseq - Okinawa egg REP3.reverse | `Okinawa_egg_REP3.reverse.bigWig` | 30.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 59 | RNAseq - Okinawa egg REP2.forward | `Okinawa_egg_REP2.forward.bigWig` | 19.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 60 | RNAseq - Okinawa tailbud REP4.forward | `Okinawa_tailbud_REP4.forward.bigWig` | 36.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 61 | RNAseq - Okinawa tailshift REP5.reverse | `Okinawa_tailshift_REP5.reverse.bigWig` | 31.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 62 | RNAseq - Okinawa hatchling REP2.reverse | `Okinawa_hatchling_REP2.reverse.bigWig` | 27.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 63 | RNAseq - Okinawa hatchling REP3.forward | `Okinawa_hatchling_REP3.forward.bigWig` | 38.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 64 | RNAseq - Okinawa tailshift REP4.forward | `Okinawa_tailshift_REP4.forward.bigWig` | 45.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 65 | RNAseq - Okinawa tailbud REP6.forward | `Okinawa_tailbud_REP6.forward.bigWig` | 27.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 66 | RNAseq - Okinawa 32cell REP2.forward | `Okinawa_32cell_REP2.forward.bigWig` | 6.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 67 | RNAseq - Okinawa egg REP1.reverse | `Okinawa_egg_REP1.reverse.bigWig` | 27.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 68 | RNAseq - Okinawa 32cell REP3.reverse | `Okinawa_32cell_REP3.reverse.bigWig` | 29.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 69 | RNAseq - Okinawa tailshift REP3.forward | `Okinawa_tailshift_REP3.forward.bigWig` | 43.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 70 | RNAseq - Okinawa hatchling REP4.forward | `Okinawa_hatchling_REP4.forward.bigWig` | 37.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 71 | RNAseq - Okinawa hatchling REP5.reverse | `Okinawa_hatchling_REP5.reverse.bigWig` | 38.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 72 | RNAseq - Okinawa tailshift REP2.reverse | `Okinawa_tailshift_REP2.reverse.bigWig` | 19.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 73 | RNAseq - Okinawa 32cell REP4.reverse | `Okinawa_32cell_REP4.reverse.bigWig` | 26.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 74 | RNAseq - Okinawa egg REP6.reverse | `Okinawa_egg_REP6.reverse.bigWig` | 25.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 75 | RNAseq - Okinawa 32cell REP5.forward | `Okinawa_32cell_REP5.forward.bigWig` | 23.5 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 76 | RNAseq - Okinawa 32cell REP4.forward | `Okinawa_32cell_REP4.forward.bigWig` | 25.9 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 77 | RNAseq - Okinawa egg REP6.forward | `Okinawa_egg_REP6.forward.bigWig` | 24.6 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 78 | RNAseq - Okinawa 32cell REP5.reverse | `Okinawa_32cell_REP5.reverse.bigWig` | 24.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 79 | RNAseq - Okinawa tailshift REP3.reverse | `Okinawa_tailshift_REP3.reverse.bigWig` | 43.5 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 80 | RNAseq - Okinawa hatchling REP4.reverse | `Okinawa_hatchling_REP4.reverse.bigWig` | 37.9 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 81 | RNAseq - Okinawa hatchling REP5.forward | `Okinawa_hatchling_REP5.forward.bigWig` | 38.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 82 | RNAseq - Okinawa tailshift REP2.forward | `Okinawa_tailshift_REP2.forward.bigWig` | 19.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 83 | RNAseq - Okinawa tailbud REP6.reverse | `Okinawa_tailbud_REP6.reverse.bigWig` | 27.6 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 84 | RNAseq - Okinawa 32cell REP2.reverse | `Okinawa_32cell_REP2.reverse.bigWig` | 6.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 85 | RNAseq - Okinawa egg REP1.forward | `Okinawa_egg_REP1.forward.bigWig` | 26.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 86 | RNAseq - Okinawa 32cell REP3.forward | `Okinawa_32cell_REP3.forward.bigWig` | 28.9 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 87 | RNAseq - Okinawa tailshift REP5.forward | `Okinawa_tailshift_REP5.forward.bigWig` | 31.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 88 | RNAseq - Okinawa hatchling REP2.forward | `Okinawa_hatchling_REP2.forward.bigWig` | 26.9 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 89 | RNAseq - Okinawa hatchling REP3.reverse | `Okinawa_hatchling_REP3.reverse.bigWig` | 38.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 90 | RNAseq - Okinawa tailshift REP4.reverse | `Okinawa_tailshift_REP4.reverse.bigWig` | 45.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 91 | RNAseq - Okinawa heartbeat REP1.forward | `Okinawa_heartbeat_REP1.forward.bigWig` | 31.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 92 | RNAseq - Okinawa heartbeat REP6.forward | `Okinawa_heartbeat_REP6.forward.bigWig` | 32.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 93 | RNAseq - Okinawa heartbeat REP6.reverse | `Okinawa_heartbeat_REP6.reverse.bigWig` | 32.7 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 94 | RNAseq - Okinawa heartbeat REP1.reverse | `Okinawa_heartbeat_REP1.reverse.bigWig` | 31.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 95 | RNAseq - Okinawa heartbeat REP3.reverse | `Okinawa_heartbeat_REP3.reverse.bigWig` | 45.1 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 96 | RNAseq - Okinawa heartbeat REP2.forward | `Okinawa_heartbeat_REP2.forward.bigWig` | 17.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 97 | RNAseq - Okinawa heartbeat REP5.forward | `Okinawa_heartbeat_REP5.forward.bigWig` | 33.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 98 | RNAseq - Okinawa heartbeat REP4.reverse | `Okinawa_heartbeat_REP4.reverse.bigWig` | 47.2 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 99 | RNAseq - Okinawa heartbeat REP5.reverse | `Okinawa_heartbeat_REP5.reverse.bigWig` | 33.3 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 100 | RNAseq - Okinawa heartbeat REP4.forward | `Okinawa_heartbeat_REP4.forward.bigWig` | 47.4 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 101 | RNAseq - Okinawa heartbeat REP3.forward | `Okinawa_heartbeat_REP3.forward.bigWig` | 45.0 MB | Reference bigwig track for OKI.I69 (RNAseq) |
| 102 | RNAseq - Okinawa heartbeat REP2.reverse | `Okinawa_heartbeat_REP2.reverse.bigWig` | 16.8 MB | Reference bigwig track for OKI.I69 (RNAseq) |
<!-- END GENERATED -->
