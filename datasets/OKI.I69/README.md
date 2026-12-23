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
| 1 | assembly - OKI.I69 | `OKI.I69.fa` | 65.6 MB | Genome assembly: I69 genome (OKI.I69, GCA_907165135.1), Oikopleura dioica. |
| 2 | assembly - OKI.I69.fa | `OKI.I69.fa.fai` | 543 B | FASTA index (.fai) of the I69 genome (OKI.I69, GCA_907165135.1). |

### ATAC-seq (10)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 20 | ATACseq - Okinawa heartbeat REP1.mLb.clN | `Okinawa_heartbeat_REP1.mLb.clN.bigWig` | 76.7 MB | ATAC-seq signal of heartbeat, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 21 | ATACseq - Okinawa heartbeat REP2.mLb.clN | `Okinawa_heartbeat_REP2.mLb.clN.bigWig` | 49.0 MB | ATAC-seq signal of heartbeat, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 22 | ATACseq - Okinawa tailbud REP3.mLb.clN | `Okinawa_tailbud_REP3.mLb.clN.bigWig` | 41.8 MB | ATAC-seq signal of tailbud, replicate 3, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 23 | ATACseq - Okinawa tailbud REP4.mLb.clN | `Okinawa_tailbud_REP4.mLb.clN.bigWig` | 23.8 MB | ATAC-seq signal of tailbud, replicate 4, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 24 | ATACseq - Okinawa hatchling REP1.mLb.clN | `Okinawa_hatchling_REP1.mLb.clN.bigWig` | 48.2 MB | ATAC-seq signal of hatchling, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 25 | ATACseq - Okinawa tailbud REP2.mLb.clN | `Okinawa_tailbud_REP2.mLb.clN.bigWig` | 26.2 MB | ATAC-seq signal of tailbud, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 26 | ATACseq - Okinawa hatchling REP2.mLb.clN | `Okinawa_hatchling_REP2.mLb.clN.bigWig` | 84.1 MB | ATAC-seq signal of hatchling, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 27 | ATACseq - Okinawa hatchling REP3.mLb.clN | `Okinawa_hatchling_REP3.mLb.clN.bigWig` | 81.7 MB | ATAC-seq signal of hatchling, replicate 3, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 28 | ATACseq - Okinawa tailbud REP1.mLb.clN | `Okinawa_tailbud_REP1.mLb.clN.bigWig` | 43.0 MB | ATAC-seq signal of tailbud, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |
| 29 | ATACseq - Okinawa hatchling REP4.mLb.clN | `Okinawa_hatchling_REP4.mLb.clN.bigWig` | 44.9 MB | ATAC-seq signal of hatchling, replicate 4, on the I69 genome (OKI.I69, GCA_907165135.1). nf-core/atacseq 2.1dev. |

### CAGE peaks (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 121 | CAGE peaks - consensus clusters no OKItoOKI | `consensus_clusters_no_OKItoOKI.bed` | 818.3 KB | CAGE consensus clusters of non-trans-spliced transcripts on the I69 genome (OKI.I69, GCA_907165135.1). Earlier set. |
| 122 | CAGE peaks - consensus clusters sl OKItoOKI | `consensus_clusters_sl_OKItoOKI.bed` | 416.8 KB | CAGE consensus clusters of trans-spliced (SL) transcripts on the I69 genome (OKI.I69, GCA_907165135.1). Earlier set. |

### CEs (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 8 | CEs - ce 50 45 bar | `ce__50__45_bar.bigWig` | 480.0 KB | Signal of conserved elements between I69 and Bar2_p4: at least 45 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 9 | CEs - ce 50 48 bar | `ce__50__48_bar.bed` | 1.0 MB | Regions of conserved elements between I69 and Bar2_p4: at least 48 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 10 | CEs - ce 50 48 bar | `ce__50__48_bar.bigWig` | 421.5 KB | Signal of conserved elements between I69 and Bar2_p4: at least 48 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 11 | CEs - ce 50 45 osa | `ce__50__45_osa.bigWig` | 480.4 KB | Signal of conserved elements between I69 and Osaka lineage: at least 45 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 12 | CEs - ce 50 48 osa | `ce__50__48_osa.bigWig` | 422.9 KB | Signal of conserved elements between I69 and Osaka lineage: at least 48 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 13 | CEs - ce 50 45 osa | `ce__50__45_osa.bed` | 3.7 MB | Regions of conserved elements between I69 and Osaka lineage: at least 45 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 14 | CEs - ce 50 35 osa | `ce__50__35_osa.bed` | 9.1 MB | Regions of conserved elements between I69 and Osaka lineage: at least 35 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 15 | CEs - ce 50 35 bar | `ce__50__35_bar.bed` | 8.9 MB | Regions of conserved elements between I69 and Bar2_p4: at least 35 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 16 | CEs - ce 50 45 bar | `ce__50__45_bar.bed` | 3.7 MB | Regions of conserved elements between I69 and Bar2_p4: at least 45 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 17 | CEs - ce 50 35 osa | `ce__50__35_osa.bigWig` | 531.5 KB | Signal of conserved elements between I69 and Osaka lineage: at least 35 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 18 | CEs - ce 50 48 osa | `ce__50__48_osa.bed` | 1.1 MB | Regions of conserved elements between I69 and Osaka lineage: at least 48 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 19 | CEs - ce 50 35 bar | `ce__50__35_bar.bigWig` | 530.0 KB | Signal of conserved elements between I69 and Bar2_p4: at least 35 identical positions in 50 bp windows. On the I69 genome (OKI.I69, GCA_907165135.1). |

### conservation track (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 32 | conservation track - oiko 4 sp | `oiko_4_sp.bw` | 85.7 MB | Conservation score across 4 Oikopleura genomes, on the I69 genome (OKI.I69, GCA_907165135.1). |

### CUT and Tag (12)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 104 | CUT and Tag - TB H3K4me3 R2 | `TB_H3K4me3_R2.bigWig` | 491.0 KB | CUT&Tag signal of H3K4me3 in tailbud, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 105 | CUT and Tag - TB H3K27ac R2 | `TB_H3K27ac_R2.bigWig` | 1.2 MB | CUT&Tag signal of H3K27ac in tailbud, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 106 | CUT and Tag - TB H3K4me3 R4 | `TB_H3K4me3_R4.bigWig` | 1.5 MB | CUT&Tag signal of H3K4me3 in tailbud, replicate 4, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 107 | CUT and Tag - TB H3K27ac R4 | `TB_H3K27ac_R4.bigWig` | 1.7 MB | CUT&Tag signal of H3K27ac in tailbud, replicate 4, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 108 | CUT and Tag - TB H3K27me3 R2 | `TB_H3K27me3_R2.bigWig` | 1.4 MB | CUT&Tag signal of H3K27me3 in tailbud, replicate 2, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 109 | CUT and Tag - TB H3K4me3 R3 | `TB_H3K4me3_R3.bigWig` | 486.0 KB | CUT&Tag signal of H3K4me3 in tailbud, replicate 3, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 110 | CUT and Tag - TB H3K27ac R1 | `TB_H3K27ac_R1.bigWig` | 2.9 MB | CUT&Tag signal of H3K27ac in tailbud, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 111 | CUT and Tag - TB H3K27ac R3 | `TB_H3K27ac_R3.bigWig` | 639.6 KB | CUT&Tag signal of H3K27ac in tailbud, replicate 3, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 112 | CUT and Tag - TB H3K4me3 R1 | `TB_H3K4me3_R1.bigWig` | 1.4 MB | CUT&Tag signal of H3K4me3 in tailbud, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 113 | CUT and Tag - TB H3K27me3 R1 | `TB_H3K27me3_R1.bigWig` | 2.6 MB | CUT&Tag signal of H3K27me3 in tailbud, replicate 1, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 114 | CUT and Tag - TB H3K27me3 R3 | `TB_H3K27me3_R3.bigWig` | 867.9 KB | CUT&Tag signal of H3K27me3 in tailbud, replicate 3, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 115 | CUT and Tag - TB H3K27ac R5 | `TB_H3K27ac_R5.bigWig` | 1.2 MB | CUT&Tag signal of H3K27ac in tailbud, replicate 5, on the I69 genome (OKI.I69, GCA_907165135.1). |

### Gene annotations (4)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 4 | annotation - Knowngenesfromtheliterature | `Knowngenesfromtheliterature.gff` | 188.7 KB | Manually placed genes known from the literature, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 5 | annotation - OKI.I69 v2.3 | `OKI.I69_v2.3.gff3` | 33.7 MB | Gene annotation v2.3 of the I69 genome (OKI.I69, GCA_907165135.1), build of 18 April 2024. Use the build with function names (dataset 7) instead. |
| 6 | annotation - OKI2018 I69 1.0.AATAAA | `OKI2018_I69_1.0.AATAAA.bed` | 4.9 MB | Positions of the polyadenylation signal AATAAA on the I69 genome (OKI.I69, GCA_907165135.1). |
| 7 | annotation - OKI.I69 v2.3.annotated | `OKI.I69_v2.3.annotated.gff3` | 35.1 MB | Reference gene annotation v2.3 of the I69 genome (OKI.I69, GCA_907165135.1), with orthogroups and function names. 17,426 genes. |

### Gene annotations / Liftoff (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 103 | liftoff - norway to oki gene models polished | `norway_to_oki_gene_models_polished.gff3` | 29.0 MB | Gene models of the Norwegian reference moved to the I69 genome (OKI.I69, GCA_907165135.1) with Liftoff. |

### GRB and CNEs (3)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 116 | GRB and CNEs - oki grb | `oki_grb.gff3` | 13.3 KB | 96 genomic regulatory blocks (GRBs): regions of high CNE density found on I69 with a hidden Markov model. |
| 117 | GRB and CNEs - oki CNEs 96 | `oki_CNEs_96.bed` | 211.4 KB | Conserved noncoding elements (CNEs) at 96 % identity between Oikopleura dioica lineages, overlapping coding sequence by less than 25 bp. On the I69 genome (OKI.I69, GCA_907165135.1). |
| 118 | GRB and CNEs - oki CNEs 96 | `oki_CNEs_96.bigWig` | 392.4 KB | Density of conserved noncoding elements (CNEs) at 96 % identity between Oikopleura dioica lineages, overlapping coding sequence by less than 25 bp. 1 kb tiles, smoothed, on the I69 genome (OKI.I69, GCA_907165135.1). |

### JASPAR 2024 urochordate footprints (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 30 | JASPAR 2024 urochordate footprints - oki tailbud unbound | `oki_tailbud_unbound.gff3` | 33.4 MB | Transcription factor motifs (JASPAR 2024, urochordates) classed as unbound in tailbud from ATAC-seq footprints, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 31 | JASPAR 2024 urochordate footprints - oki tailbud bound | `oki_tailbud_bound.gff3` | 2.9 MB | Transcription factor motifs (JASPAR 2024, urochordates) classed as bound in tailbud from ATAC-seq footprints, on the I69 genome (OKI.I69, GCA_907165135.1). |

### merged RNAseq (6)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 123 | merged RNAseq - 6 tailshift | `6_tailshift.bigWig` | 154.1 MB | RNA-seq signal of tailshift, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 124 | merged RNAseq - 2 32cell | `2_32cell.bigWig` | 78.9 MB | RNA-seq signal of 32-cell, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 125 | merged RNAseq - 4 hatchling | `4_hatchling.bigWig` | 118.1 MB | RNA-seq signal of hatchling, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 126 | merged RNAseq - 1 egg | `1_egg.bigWig` | 78.9 MB | RNA-seq signal of egg, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 127 | merged RNAseq - 3 tailbud | `3_tailbud.bigWig` | 100.1 MB | RNA-seq signal of tailbud, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 128 | merged RNAseq - 5 heartbeat | `5_heartbeat.bigWig` | 151.7 MB | RNA-seq signal of heartbeat, replicates merged, both strands together, on the I69 genome (OKI.I69, GCA_907165135.1). |

### proteome alignment (2)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 119 | proteome alignment - Odio UP000001307 OKI2018 I69 1.0.01.m2m aln | `Odio_UP000001307___OKI2018_I69_1.0.01.m2m_aln.gff` | 17.5 MB | Alignment of the Oikopleura dioica UniProt proteome (UP000001307) to the I69 genome (OKI.I69, GCA_907165135.1). |
| 120 | proteome alignment - Cint UP000008144 OKI2018 I69 1.0.01.m2m aln | `Cint_UP000008144___OKI2018_I69_1.0.01.m2m_aln.gff` | 9.6 MB | Alignment of the Ciona intestinalis UniProt proteome (UP000008144) to the I69 genome (OKI.I69, GCA_907165135.1). |

### repeats (1)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 3 | repeats - OKI2018 I69.repeats | `OKI2018_I69.repeats.gff` | 4.2 MB | Repeats on the I69 genome (OKI.I69, GCA_907165135.1). |

### RNA-seq (70)

| ID | Name | File | Size | Description |
|---:|---|---|---:|---|
| 33 | RNAseq - Okinawa tailbud REP5.forward | `Okinawa_tailbud_REP5.forward.bigWig` | 32.7 MB | RNA-seq signal of tailbud, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 34 | RNAseq - Okinawa 32cell REP1.forward | `Okinawa_32cell_REP1.forward.bigWig` | 22.0 MB | RNA-seq signal of 32-cell, replicate 1, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 35 | RNAseq - Okinawa egg REP3.forward | `Okinawa_egg_REP3.forward.bigWig` | 29.2 MB | RNA-seq signal of egg, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 36 | RNAseq - Okinawa egg REP2.reverse | `Okinawa_egg_REP2.reverse.bigWig` | 20.1 MB | RNA-seq signal of egg, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 37 | RNAseq - Okinawa tailbud REP4.reverse | `Okinawa_tailbud_REP4.reverse.bigWig` | 36.8 MB | RNA-seq signal of tailbud, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 38 | RNAseq - Okinawa tailshift REP6.reverse | `Okinawa_tailshift_REP6.reverse.bigWig` | 39.8 MB | RNA-seq signal of tailshift, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 39 | RNAseq - Okinawa hatchling REP1.reverse | `Okinawa_hatchling_REP1.reverse.bigWig` | 36.8 MB | RNA-seq signal of hatchling, replicate 1, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 40 | RNAseq - Okinawa tailbud REP3.reverse | `Okinawa_tailbud_REP3.reverse.bigWig` | 35.8 MB | RNA-seq signal of tailbud, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 41 | RNAseq - Okinawa egg REP5.reverse | `Okinawa_egg_REP5.reverse.bigWig` | 28.6 MB | RNA-seq signal of egg, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 42 | RNAseq - Okinawa egg REP4.forward | `Okinawa_egg_REP4.forward.bigWig` | 28.3 MB | RNA-seq signal of egg, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 43 | RNAseq - Okinawa 32cell REP6.forward | `Okinawa_32cell_REP6.forward.bigWig` | 17.7 MB | RNA-seq signal of 32-cell, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 44 | RNAseq - Okinawa tailbud REP2.forward | `Okinawa_tailbud_REP2.forward.bigWig` | 5.3 MB | RNA-seq signal of tailbud, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 45 | RNAseq - Okinawa hatchling REP6.reverse | `Okinawa_hatchling_REP6.reverse.bigWig` | 24.1 MB | RNA-seq signal of hatchling, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 46 | RNAseq - Okinawa tailshift REP1.reverse | `Okinawa_tailshift_REP1.reverse.bigWig` | 32.1 MB | RNA-seq signal of tailshift, replicate 1, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 47 | RNAseq - Okinawa hatchling REP6.forward | `Okinawa_hatchling_REP6.forward.bigWig` | 24.0 MB | RNA-seq signal of hatchling, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 48 | RNAseq - Okinawa tailshift REP1.forward | `Okinawa_tailshift_REP1.forward.bigWig` | 32.1 MB | RNA-seq signal of tailshift, replicate 1, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 49 | RNAseq - Okinawa tailbud REP3.forward | `Okinawa_tailbud_REP3.forward.bigWig` | 35.4 MB | RNA-seq signal of tailbud, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 50 | RNAseq - Okinawa egg REP5.forward | `Okinawa_egg_REP5.forward.bigWig` | 27.8 MB | RNA-seq signal of egg, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 51 | RNAseq - Okinawa egg REP4.reverse | `Okinawa_egg_REP4.reverse.bigWig` | 29.2 MB | RNA-seq signal of egg, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 52 | RNAseq - Okinawa 32cell REP6.reverse | `Okinawa_32cell_REP6.reverse.bigWig` | 18.4 MB | RNA-seq signal of 32-cell, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 53 | RNAseq - Okinawa tailbud REP2.reverse | `Okinawa_tailbud_REP2.reverse.bigWig` | 5.3 MB | RNA-seq signal of tailbud, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 54 | RNAseq - Okinawa tailshift REP6.forward | `Okinawa_tailshift_REP6.forward.bigWig` | 39.6 MB | RNA-seq signal of tailshift, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 55 | RNAseq - Okinawa hatchling REP1.forward | `Okinawa_hatchling_REP1.forward.bigWig` | 36.7 MB | RNA-seq signal of hatchling, replicate 1, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 56 | RNAseq - Okinawa tailbud REP5.reverse | `Okinawa_tailbud_REP5.reverse.bigWig` | 33.0 MB | RNA-seq signal of tailbud, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 57 | RNAseq - Okinawa 32cell REP1.reverse | `Okinawa_32cell_REP1.reverse.bigWig` | 22.7 MB | RNA-seq signal of 32-cell, replicate 1, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 58 | RNAseq - Okinawa egg REP3.reverse | `Okinawa_egg_REP3.reverse.bigWig` | 30.0 MB | RNA-seq signal of egg, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 59 | RNAseq - Okinawa egg REP2.forward | `Okinawa_egg_REP2.forward.bigWig` | 19.4 MB | RNA-seq signal of egg, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 60 | RNAseq - Okinawa tailbud REP4.forward | `Okinawa_tailbud_REP4.forward.bigWig` | 36.1 MB | RNA-seq signal of tailbud, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 61 | RNAseq - Okinawa tailshift REP5.reverse | `Okinawa_tailshift_REP5.reverse.bigWig` | 31.3 MB | RNA-seq signal of tailshift, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 62 | RNAseq - Okinawa hatchling REP2.reverse | `Okinawa_hatchling_REP2.reverse.bigWig` | 27.0 MB | RNA-seq signal of hatchling, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 63 | RNAseq - Okinawa hatchling REP3.forward | `Okinawa_hatchling_REP3.forward.bigWig` | 38.1 MB | RNA-seq signal of hatchling, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 64 | RNAseq - Okinawa tailshift REP4.forward | `Okinawa_tailshift_REP4.forward.bigWig` | 45.8 MB | RNA-seq signal of tailshift, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 65 | RNAseq - Okinawa tailbud REP6.forward | `Okinawa_tailbud_REP6.forward.bigWig` | 27.3 MB | RNA-seq signal of tailbud, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 66 | RNAseq - Okinawa 32cell REP2.forward | `Okinawa_32cell_REP2.forward.bigWig` | 6.1 MB | RNA-seq signal of 32-cell, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 67 | RNAseq - Okinawa egg REP1.reverse | `Okinawa_egg_REP1.reverse.bigWig` | 27.2 MB | RNA-seq signal of egg, replicate 1, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 68 | RNAseq - Okinawa 32cell REP3.reverse | `Okinawa_32cell_REP3.reverse.bigWig` | 29.7 MB | RNA-seq signal of 32-cell, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 69 | RNAseq - Okinawa tailshift REP3.forward | `Okinawa_tailshift_REP3.forward.bigWig` | 43.2 MB | RNA-seq signal of tailshift, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 70 | RNAseq - Okinawa hatchling REP4.forward | `Okinawa_hatchling_REP4.forward.bigWig` | 37.7 MB | RNA-seq signal of hatchling, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 71 | RNAseq - Okinawa hatchling REP5.reverse | `Okinawa_hatchling_REP5.reverse.bigWig` | 38.3 MB | RNA-seq signal of hatchling, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 72 | RNAseq - Okinawa tailshift REP2.reverse | `Okinawa_tailshift_REP2.reverse.bigWig` | 19.7 MB | RNA-seq signal of tailshift, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 73 | RNAseq - Okinawa 32cell REP4.reverse | `Okinawa_32cell_REP4.reverse.bigWig` | 26.7 MB | RNA-seq signal of 32-cell, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 74 | RNAseq - Okinawa egg REP6.reverse | `Okinawa_egg_REP6.reverse.bigWig` | 25.4 MB | RNA-seq signal of egg, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 75 | RNAseq - Okinawa 32cell REP5.forward | `Okinawa_32cell_REP5.forward.bigWig` | 23.5 MB | RNA-seq signal of 32-cell, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 76 | RNAseq - Okinawa 32cell REP4.forward | `Okinawa_32cell_REP4.forward.bigWig` | 25.9 MB | RNA-seq signal of 32-cell, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 77 | RNAseq - Okinawa egg REP6.forward | `Okinawa_egg_REP6.forward.bigWig` | 24.6 MB | RNA-seq signal of egg, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 78 | RNAseq - Okinawa 32cell REP5.reverse | `Okinawa_32cell_REP5.reverse.bigWig` | 24.2 MB | RNA-seq signal of 32-cell, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 79 | RNAseq - Okinawa tailshift REP3.reverse | `Okinawa_tailshift_REP3.reverse.bigWig` | 43.5 MB | RNA-seq signal of tailshift, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 80 | RNAseq - Okinawa hatchling REP4.reverse | `Okinawa_hatchling_REP4.reverse.bigWig` | 37.9 MB | RNA-seq signal of hatchling, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 81 | RNAseq - Okinawa hatchling REP5.forward | `Okinawa_hatchling_REP5.forward.bigWig` | 38.0 MB | RNA-seq signal of hatchling, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 82 | RNAseq - Okinawa tailshift REP2.forward | `Okinawa_tailshift_REP2.forward.bigWig` | 19.7 MB | RNA-seq signal of tailshift, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 83 | RNAseq - Okinawa tailbud REP6.reverse | `Okinawa_tailbud_REP6.reverse.bigWig` | 27.6 MB | RNA-seq signal of tailbud, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 84 | RNAseq - Okinawa 32cell REP2.reverse | `Okinawa_32cell_REP2.reverse.bigWig` | 6.3 MB | RNA-seq signal of 32-cell, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 85 | RNAseq - Okinawa egg REP1.forward | `Okinawa_egg_REP1.forward.bigWig` | 26.4 MB | RNA-seq signal of egg, replicate 1, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 86 | RNAseq - Okinawa 32cell REP3.forward | `Okinawa_32cell_REP3.forward.bigWig` | 28.9 MB | RNA-seq signal of 32-cell, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 87 | RNAseq - Okinawa tailshift REP5.forward | `Okinawa_tailshift_REP5.forward.bigWig` | 31.2 MB | RNA-seq signal of tailshift, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 88 | RNAseq - Okinawa hatchling REP2.forward | `Okinawa_hatchling_REP2.forward.bigWig` | 26.9 MB | RNA-seq signal of hatchling, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 89 | RNAseq - Okinawa hatchling REP3.reverse | `Okinawa_hatchling_REP3.reverse.bigWig` | 38.4 MB | RNA-seq signal of hatchling, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 90 | RNAseq - Okinawa tailshift REP4.reverse | `Okinawa_tailshift_REP4.reverse.bigWig` | 45.7 MB | RNA-seq signal of tailshift, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 91 | RNAseq - Okinawa heartbeat REP1.forward | `Okinawa_heartbeat_REP1.forward.bigWig` | 31.2 MB | RNA-seq signal of heartbeat, replicate 1, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 92 | RNAseq - Okinawa heartbeat REP6.forward | `Okinawa_heartbeat_REP6.forward.bigWig` | 32.8 MB | RNA-seq signal of heartbeat, replicate 6, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 93 | RNAseq - Okinawa heartbeat REP6.reverse | `Okinawa_heartbeat_REP6.reverse.bigWig` | 32.7 MB | RNA-seq signal of heartbeat, replicate 6, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 94 | RNAseq - Okinawa heartbeat REP1.reverse | `Okinawa_heartbeat_REP1.reverse.bigWig` | 31.0 MB | RNA-seq signal of heartbeat, replicate 1, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 95 | RNAseq - Okinawa heartbeat REP3.reverse | `Okinawa_heartbeat_REP3.reverse.bigWig` | 45.1 MB | RNA-seq signal of heartbeat, replicate 3, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 96 | RNAseq - Okinawa heartbeat REP2.forward | `Okinawa_heartbeat_REP2.forward.bigWig` | 17.0 MB | RNA-seq signal of heartbeat, replicate 2, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 97 | RNAseq - Okinawa heartbeat REP5.forward | `Okinawa_heartbeat_REP5.forward.bigWig` | 33.4 MB | RNA-seq signal of heartbeat, replicate 5, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 98 | RNAseq - Okinawa heartbeat REP4.reverse | `Okinawa_heartbeat_REP4.reverse.bigWig` | 47.2 MB | RNA-seq signal of heartbeat, replicate 4, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 99 | RNAseq - Okinawa heartbeat REP5.reverse | `Okinawa_heartbeat_REP5.reverse.bigWig` | 33.3 MB | RNA-seq signal of heartbeat, replicate 5, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 100 | RNAseq - Okinawa heartbeat REP4.forward | `Okinawa_heartbeat_REP4.forward.bigWig` | 47.4 MB | RNA-seq signal of heartbeat, replicate 4, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 101 | RNAseq - Okinawa heartbeat REP3.forward | `Okinawa_heartbeat_REP3.forward.bigWig` | 45.0 MB | RNA-seq signal of heartbeat, replicate 3, forward strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
| 102 | RNAseq - Okinawa heartbeat REP2.reverse | `Okinawa_heartbeat_REP2.reverse.bigWig` | 16.8 MB | RNA-seq signal of heartbeat, replicate 2, reverse strand, on the I69 genome (OKI.I69, GCA_907165135.1). |
<!-- END GENERATED -->
