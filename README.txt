Human Genome Simulation Pack
============================

A separate itch.io-ready pack of interactive 3D Python simulations built with VPython.

This pack is separate from the DNA Simulation Pack, Atom & Bonding Simulation Pack,
and Cell & Origin of Life Simulation Pack.

Included simulations
--------------------
1. Human Genome Chromosome Map
2. Human Genome Replication
3. Human Genome Mutation
4. Gene Expression Inside a Cell
5. Genome-to-Trait Expression

Install
-------
Install Python 3, then install the required package:

    pip install -r requirements.txt

Run the launcher
----------------
From inside this folder:

    python launch.py

Run an individual simulation
----------------------------
    python simulations/human_genome_chromosome_map_ai_vpython.py
    python simulations/human_genome_replication_ai_simulation.py
    python simulations/human_genome_mutation_ai_simulation.py
    python simulations/gene_expression_inside_cell_ai_vpython_fixed_v2.py
    python simulations/genome_to_trait_expression_ai_simulation.py

Common controls
---------------
A       toggle AI/autonomous controller
P       pause/resume
R       reset
M       cycle AI behavior mode
O       human override / organize / pulse, depending on the simulation
C       clear temporary particles, trails, or marks
+ / -   adjust AI intensity or simulation speed
H / ?   print controls

Important note
--------------
These are visual and educational simulations, not exact molecular biology, genetics,
inheritance, medical, or phenotype-prediction models.

itch.io upload suggestion
-------------------------
Upload this entire folder as a ZIP file. Set the itch.io project kind to Downloadable.
This is not an HTML/browser game unless later converted or packaged differently.
