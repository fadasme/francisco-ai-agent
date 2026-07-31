from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, "/Users/fadasme/AI-Projects/shared-core")

from agents.coordinator.src.main import route


QUERIES = [
    ("architect", "Necesito arquitectura para integrar CRM, ERP y portal web"),
    ("frontend", "Necesito frontend para la pantalla de login"),
    ("backend", "Necesito backend para una API de login"),
    ("qa", "Necesito QA para una funcionalidad de login"),
    ("devops", "Necesito DevOps para CI/CD y despliegue a producción"),
    ("strategist", "¿Cómo estructuro una PMO?"),
    ("director", "Necesito una revisión completa de la solución"),
]


def print_block(title, text):
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)
    print(text)


def main():
    print("\nNexera AI Demo de Agentes\n")

    for label, query in QUERIES:
        result = route(query)

        print_block(
            f"[{label.upper()}] {query}",
            result["response"]
        )

        if result["sources"]:
            print("\nFuentes:")
            for source in result["sources"]:
                print("-", source)


if __name__ == "__main__":
    main()
