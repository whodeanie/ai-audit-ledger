from ai_audit_ledger.core import Ledger, Entry

def test_valid_ledger_verifies():
    ledger = Ledger()
    ledger.append("model.called", {"model": "secure"})
    ledger.append("answer.returned", {"citations": 2})
    assert ledger.verify()

def test_tampering_is_detected():
    ledger = Ledger()
    entry = ledger.append("model.called", {"model": "secure"})
    ledger.entries[0] = Entry(entry.index, entry.event, {"model": "changed"}, entry.previous_hash, entry.hash)
    assert not ledger.verify()
