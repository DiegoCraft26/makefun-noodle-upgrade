import os
import sys

FRASE = "Fry the drained noodles in butter with garlic and chili until the edges turn crisp and deeply golden, then top with a jammy egg so the yolk spills into a rich, glossy sauce."


def main() -> None:
    if len(sys.argv) > 1:
        ruta = sys.argv[1]
    else:
        os.makedirs("/output", exist_ok=True)
        ruta = "/output/entry.txt"
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(FRASE)


if __name__ == "__main__":
    main()
