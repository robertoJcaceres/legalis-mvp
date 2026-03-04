import re

def limpiar_texto(texto: str) -> str:
    # Quitar líneas típicas de paginación/encabezados (ajusta si ves otros patrones)
    texto = re.sub(r'^\s*Expediente\s+\d+-\d+.*$', '', texto, flags=re.MULTILINE)
    texto = re.sub(r'^\s*Página\s+No\..*$', '', texto, flags=re.MULTILINE)

    # Normalizar saltos y espacios
    texto = texto.replace("\r\n", "\n").replace("\r", "\n")
    texto = re.sub(r'\n{3,}', '\n\n', texto)  # máximo doble salto
    texto = re.sub(r'[ \t]{2,}', ' ', texto)  # espacios dobles

    return texto.strip()


def chunk_text(texto: str, chunk_chars: int = 1200, overlap: int = 200) -> list[str]:
    # Chunking simple por caracteres con solape
    chunks = []
    i = 0
    n = len(texto)
    while i < n:
        end = min(i + chunk_chars, n)
        chunk = texto[i:end].strip()
        if chunk:
            chunks.append(chunk)
        i = end - overlap
        if i < 0:
            i = 0
        if end == n:
            break
    return chunks