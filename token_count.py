#!/usr/bin/env python3
"""token_count - Estimate LLM token counts for text."""
import sys, re, json

def estimate_tokens(text, method='words'):
    if method == 'words':
        return int(len(text.split()) * 1.3)
    elif method == 'chars':
        return len(text) // 4
    elif method == 'whitespace':
        tokens = re.findall(r'\S+|\s+', text)
        return int(len(tokens) * 0.7)
    return len(text) // 4

def main():
    args = sys.argv[1:]
    if '-h' in args:
        print("Usage: token_count.py [FILE...] [--method words|chars] [--json]"); return
    method = args[args.index('--method')+1] if '--method' in args else 'chars'
    as_json = '--json' in args
    files = [a for a in args if not a.startswith('-') and a != method]
    
    if not files:
        text = sys.stdin.read()
        tokens = estimate_tokens(text, method)
        if as_json: print(json.dumps({'tokens': tokens, 'chars': len(text), 'words': len(text.split()), 'lines': text.count('\n')}))
        else: print(f"~{tokens:,} tokens | {len(text):,} chars | {len(text.split()):,} words")
        return
    
    total_tokens = 0
    for f in files:
        text = open(f).read()
        tokens = estimate_tokens(text, method)
        total_tokens += tokens
        print(f"  {f}: ~{tokens:,} tokens ({len(text):,} chars)")
    if len(files) > 1:
        print(f"  TOTAL: ~{total_tokens:,} tokens")

if __name__ == '__main__': main()
