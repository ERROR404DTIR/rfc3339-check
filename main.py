import argparse, datetime, re, sys
PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")
def parse(value):
    if not PATTERN.fullmatch(value): raise ValueError('not an RFC 3339 timestamp')
    return datetime.datetime.fromisoformat(value.replace('Z','+00:00'))
def main():
    p=argparse.ArgumentParser(description='Validate RFC 3339 timestamps'); p.add_argument('values',nargs='*'); p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    if a.self_test:
        assert parse('2026-12-03T00:00:00Z').utcoffset()==datetime.timedelta(0)
        try: parse('yesterday')
        except ValueError: pass
        else: raise AssertionError('invalid input accepted')
        print('self-test: OK'); return
    for v in a.values:
        try: print(f'OK  {v}  ->  {parse(v).isoformat()}')
        except ValueError as e: print(f'ERR {v}: {e}',file=sys.stderr)
if __name__=='__main__': main()
