from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class CSVTable:
    headers: Optional[List[str]] = None
    rows: List[List[str]] = field(default_factory=list)

    @property
    def column_count(self) -> int:
        if self.headers is not None:
            return len(self.headers)
        if self.rows:
            return len(self.rows[0])
        return 0
