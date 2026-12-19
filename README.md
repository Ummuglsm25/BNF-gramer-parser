# BNF Gramer Parser
A Python program that reads a grammar written in BNF, parses sentences against it, draws the parse tree and outputs it as JSON.

## Features
- Reads a BNF grammar file (`<symbol> ::= ... | ...`)
- Recursive descent parsing with backtracking
- Parse tree image for valid sentences (Graphviz, PNG)
- JSON representation of the parse tree
- For invalid sentences, reports where the error occurs, what was expected and why the sentence is invalid
- Clear error messages for missing or empty input files

## Usage
Put your grammar in `grammar2.txt` and the sentences (one per line) in `sentences2.txt`, in the same folder as `main.py`. You can change these file names at the top of the `main()` function. Then run:
```bash
python main.py
```

## Example Gramer
```
<sentence> ::= <noun-phrase> <verb-phrase>
<noun-phrase> ::= <determiner> <noun>
<verb-phrase> ::= <verb> | <verb> <noun-phrase>
<determiner> ::= the | a
<noun> ::= cat | dog | man | telescope
<verb> ::= saw | liked | admired
```

## Example Output
<img width="920" height="642" alt="1797715778901_image" src="https://github.com/user-attachments/assets/cbe391f2-3dc0-40d0-b7eb-8646294644d9" />



## About
Developed for a university course.
