from dataclasses import dataclass, asdict
import hashlib
import json

@dataclass(frozen=True)
class Entry:
    index: int
    event: str
    detail: dict
    previous_hash: str
    hash: str

class Ledger:
    def __init__(self):
        self.entries: list[Entry] = []

    def append(self, event: str, detail: dict) -> Entry:
        previous = self.entries[-1].hash if self.entries else "GENESIS"
        payload = json.dumps({"event": event, "detail": detail, "previous": previous}, sort_keys=True)
        digest = hashlib.sha256(payload.encode()).hexdigest()
        entry = Entry(len(self.entries), event, detail, previous, digest)
        self.entries.append(entry)
        return entry

    def verify(self) -> bool:
        previous = "GENESIS"
        for entry in self.entries:
            payload = json.dumps({"event": entry.event, "detail": entry.detail, "previous": previous}, sort_keys=True)
            if entry.previous_hash != previous or hashlib.sha256(payload.encode()).hexdigest() != entry.hash:
                return False
            previous = entry.hash
        return True
