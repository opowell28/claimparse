# Turns raw X12 files into a list of segments

from dataclasses import dataclass

ISA_LENGTH = 106

Segment = list[str]

class X12FormatError(ValueError):
    # Raised when the input can't be read as an X12 file

@dataclass(frozen=True)
class Delimiters:   
    element: str    # separates elements within a segment - "*"
    component: str  # separates parts of one element - ":"
    segment: str    # ends each segment - "~"

def detect_delimeters(raw: str) -> Delimiters:
    raw = raw.lstrip()
    if not raw.startswith("ISA") or len(raw) < ISA_LENGTH:
        raise X12FormatError("File must start with a 106-character ISA segment")
    
    isa = raw[:ISA_LENGTH]
    
    return Delimiters(element=isa[3], component=isa[104], segment=isa[105])

def tokenize(raw: str) -> tuple[Delimiters, list[Segment]]:
    raw = raw.lstrip()
    delimiters = detect_delimeters(raw)
    
    segments: list[Segment] = []
    for chunk in raw.split(delimiters.segment):
        chunk = chunk.strip()
        if chunk:
            segments.append(chunk.split(delimiters.element))
            
    return delimiters, segments