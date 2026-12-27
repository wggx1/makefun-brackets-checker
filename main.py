"""Balanced brackets checker: one true/false verdict per input line."""
import os, sys

PAIRS = {')': '(', ']': '[', '}': '{'}
OPENERS = set('([{')

def balanced(line):
    stack = []
    for ch in line:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack[-1] != PAIRS[ch]:
                return False
            stack.pop()
    return not stack

def main():
    data = None
    out_path = None
    if os.path.isdir('/input'):
        for fn in sorted(os.listdir('/input')):
            if fn.endswith('.in'):
                with open(os.path.join('/input', fn), 'rb') as f:
                    data = f.read().decode('utf-8', errors='replace')
                os.makedirs('/output', exist_ok=True)
                out_path = os.path.join('/output', fn[:-3] + '.out')
                break
    if data is None:
        data = sys.stdin.buffer.read().decode('utf-8', errors='replace')
    lines = data.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    out = ['true' if balanced(line) else 'false' for line in lines]
    text = '\n'.join(out) + ('\n' if out else '')
    if out_path:
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == '__main__':
    main()
