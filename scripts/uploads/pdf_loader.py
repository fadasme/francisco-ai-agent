from pathlib import Path
from pypdf import PdfReader

from pdf2image import convert_from_path
import pytesseract

import re


UPLOAD_DIR="data/private/knowledge/uploads"


def clean(text):

    text=re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def extract_pdf_text(path):

    try:

        reader=PdfReader(path)

        text=[]

        for page in reader.pages:

            try:

                content=page.extract_text()

                if content:
                    text.append(content)

            except:
                pass

        result=clean(
            "\n".join(text)
        )

        return result

    except:

        return ""


def extract_ocr(path):

    print(
        "\nPDF sin texto. Ejecutando OCR...\n"
    )

    pages=convert_from_path(
        path
    )

    text=[]

    for page in pages:

        try:

            content=pytesseract.image_to_string(
                page,
                lang="spa"
            )

            if content:

                text.append(
                    content
                )

        except:

            pass

    return clean(
        "\n".join(text)
    )


def load_pdf(path):

    text=extract_pdf_text(
        path
    )

    if len(text)<100:

        text=extract_ocr(
            path
        )

    return text


def save_as_knowledge(
    filename,
    text
):

    name=Path(
        filename
    ).stem

    out=f"{UPLOAD_DIR}/{name}.md"

    with open(
        out,
        "w",
        encoding="utf8"
    ) as f:

        f.write(
f"""
# Documento

{filename}

# Contenido

{text}

# Metadata

Origen: PDF cargado usuario
Estado: indexado
Extracción: automática + OCR fallback
"""
        )

    return out


if __name__=="__main__":

    import sys

    if len(sys.argv)<2:

        print(
            "Uso: python pdf_loader.py archivo.pdf"
        )

        exit()

    file=sys.argv[1]

    print(
        "\nProcesando PDF...\n"
    )

    text=load_pdf(
        file
    )

    saved=save_as_knowledge(
        file,
        text
    )

    print(
        f"\nDocumento generado:\n{saved}"
    )
