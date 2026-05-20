#!/usr/bin/env python3
from pathlib import Path
import subprocess
import sys

SIM_DIR = Path(__file__).parent / "simulations"

SIMULATIONS = [
    ("Human Genome Chromosome Map", "human_genome_chromosome_map_ai_vpython.py"),
    ("Human Genome Replication", "human_genome_replication_ai_simulation.py"),
    ("Human Genome Mutation", "human_genome_mutation_ai_simulation.py"),
    ("Gene Expression Inside a Cell", "gene_expression_inside_cell_ai_vpython_fixed_v2.py"),
    ("Genome-to-Trait Expression", "genome_to_trait_expression_ai_simulation.py"),
]

def main():
    while True:
        print("\nHuman Genome Simulation Pack\n")
        for i, (title, filename) in enumerate(SIMULATIONS, 1):
            status = "ready" if (SIM_DIR / filename).exists() else "missing"
            print(f"{i}. {title} [{status}]")
        print("Q. Quit")
        choice = input("\nChoose a simulation number: ").strip().lower()
        if choice in {"q", "quit", "exit"}:
            return
        try:
            _, filename = SIMULATIONS[int(choice) - 1]
        except Exception:
            print("\nInvalid choice. Try again.")
            continue
        path = SIM_DIR / filename
        if not path.exists():
            print(f"Missing simulation file: {path}")
            continue
        subprocess.run([sys.executable, str(path)])

if __name__ == "__main__":
    main()
