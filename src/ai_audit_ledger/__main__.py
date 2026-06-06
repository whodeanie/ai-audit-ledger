from .core import Ledger
def main():
    ledger = Ledger(); ledger.append("route.selected", {"route": "secure"}); print(ledger.verify())
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
