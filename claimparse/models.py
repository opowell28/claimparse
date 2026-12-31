from dataclasses import dataclass, field
from decimal import Decimal

# A person or organization named in an NM1 segment
@dataclass
class Party:
    name: str
    identifier: str | None = None   # NPI for providers, member ID for subscribers
    
# One billed service (an SV1 segment and its DTP*472 date)
@dataclass
class ServiceLine:
    procedure_code: str
    charge: Decimal
    units: Decimal
    service_date: str | None = None

# One claim (a CLM segment) and everything attached to it
@dataclass
class Claim:
    claim_id: str
    total_charge: Decimal
    billing_provider: Party | None = None
    subscriber: Party | None = None
    diagnosis_codes: list[str] = field(default_factory=list)
    service_lines: list[ServiceLine] = field(default_factory=list)