from pypdf import PdfReader
from pathlib import Path
import shutil

print("Script extracttext.py iniciado")




def extraer_texto_pdf(path_pdf):
    reader = PdfReader(path_pdf)
    texto = ""

    for page in reader.pages:
        contenido = page.extract_text()
        if contenido:
            texto += contenido + "\n"

    return texto.strip()

def main():
    print("Entrando en main()")
    carpeta = Path("/Users/roberto/Desktop/LEGALIS/CC - AMPAROS - TRIBUTARIO")
    carpeta_extraido = carpeta / "Extraido"
    carpeta_extraido.mkdir(parents=True, exist_ok=True)
    print("Buscando PDFs en:", carpeta.resolve())
    pdfs = list(carpeta.glob("*.pdf"))
    print(f"Cantidad de PDFs encontrados: {len(pdfs)}")

    if not pdfs:
        print("No se encontraron PDFs en esa carpeta.")
        return

    for pdf in pdfs:
        print(f"\nProcesando {pdf.name}...")
        
        texto = extraer_texto_pdf(pdf)

        # Guardar en archivo txt
        output_path = pdf.with_suffix(".txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(texto)

        print("Texto guardado en:", output_path)

        print("\nPrimeros 1000 caracteres extraídos:\n")
        print(texto[:1000])
        print("\n" + "-"*60)

        # Mover PDF procesado a carpeta Extraido
        destino = carpeta_extraido / pdf.name
        shutil.move(str(pdf), str(destino))
        print(f"PDF movido a: {destino}")


if __name__ == "__main__":
    main()