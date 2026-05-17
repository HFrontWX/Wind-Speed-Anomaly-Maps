import subprocess
import sys
from pathlib import Path


def main():

    BASE = Path(__file__).resolve().parent

    print(BASE)

    modules = [
        "scripts.graficos.argentina.monthly_arg_graph",
        "scripts.graficos.brazil.monthly_brazil_graph",
        "scripts.graficos.chile.monthly_chile_graph",
        "scripts.graficos.uruguay.monthly_uruguay_graph"

    ]

    for mod in modules:
        print(f"\n▶ Ejecutando: {mod}")
        subprocess.run(
            [sys.executable, "-m", mod],
            check=True
        )


if __name__ == "__main__":
    main()