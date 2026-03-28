# token-count
Estimate LLM token counts for text files. Zero dependencies.
## Usage
```
cat prompt.txt | python3 token_count.py
python3 token_count.py *.py --json
python3 token_count.py src/*.md --method words
```
