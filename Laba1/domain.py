from dataclasses import dataclass
from datetime import datetime


@dataclass
class Patient:
    passport: str # ss ss-nnnnnn
    name: str # any str
    birth_date: datetime # yyyy-mm-dd
    phone: str # +X(XXX) XXX-XX-XX or X(XXX) XXX-XXXX
    temperature: float # XX.XX

