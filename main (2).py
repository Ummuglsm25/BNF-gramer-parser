import json
import os
from graphviz import Digraph

class Node:
    def __init__(self, symbol, children=None, value=None):
        self.symbol = symbol
        self.children = children or []
        self.value = value

    def to_dict(self):
        if self.value is not None:
            return self.value
        res = {}

        for child in self.children:
            if child.symbol in ["ε", "epsilon"]: continue
            clean_symbol = child.symbol.strip("<>")
            child_val = child.to_dict()

            if clean_symbol in res:
                if not isinstance(res[clean_symbol], list):
                    res[clean_symbol] = [res[clean_symbol]]
                res[clean_symbol].append(child_val)
            else:
                res[clean_symbol] = child_val

        return res

    def build_graph(self, dot=None, parent_id=None):
        if dot is None:
            dot = Digraph(comment='Parse Tree')
            dot.attr('node', fontname='Arial')

        current_id = str(id(self))
        label = self.symbol
        
        if self.value is not None:
            label = f"{self.symbol}\n\"{self.value}\""
            dot.node(current_id, label, shape='box', style='filled', fillcolor='purple')
        else:
            dot.node(current_id, label, shape='ellipse', style='filled', fillcolor='pink')

        if parent_id:
            dot.edge(parent_id, current_id)

        for child in self.children:
            child.build_graph(dot, current_id)
        
        return dot

class BNFParser:
    def __init__(self, grammar_file):
        self.grammar = {}
        self.start_symbol = None
        self.load_grammar(grammar_file)

    def load_grammar(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if "::=" not in line: continue
                lhs, rhs = line.split("::=")
                lhs = lhs.strip()

                if not self.start_symbol: self.start_symbol = lhs
                alts = [alt.strip().split() for alt in rhs.split("|")]
                self.grammar[lhs] = sorted(alts, key=len, reverse=True)

    def tokenize(self, sentence):
        if not sentence or sentence.strip().lower() in ["boş string", "epsilon", "ε"]:
            return []
        
        if " " not in sentence.strip():
            return list(sentence.strip())
        
        return sentence.strip().split()

    def parse(self, tokens):
        try:
            tree, index = self._recursive_parse(self.start_symbol, tokens, 0)

            if index == len(tokens):
                return True, tree, None

            else:
                error_msg = (
                    f"Where the error occurs: at token {index} (\"{tokens[index]}\")\n"
                    f"What was expected: End of sentence (EOF)\n"
                    f"Why the sentence is invalid: The grammar matched a complete structure, but extra words follow."
                )
                return False, None, error_msg

        except Exception as e:
            return False, None, str(e)

    def _recursive_parse(self, symbol, tokens, index):
        if symbol in ["ε", "epsilon"]:
            return Node("ε", value=""), index

        if symbol in self.grammar:
            deepest_error_index = -1
            best_error_msg = ""
            
            terminals = [f'"{alt[0]}"' for alt in self.grammar[symbol] 
                         if alt and alt[0] not in self.grammar and alt[0] not in ["ε", "epsilon"]]

            for alt in self.grammar[symbol]:
                current_index = index
                temp_children = []
                success = True
                
                for part in alt:
                    try:
                        child_node, next_index = self._recursive_parse(part, tokens, current_index)
                        temp_children.append(child_node)
                        current_index = next_index
                    except Exception as e:
                        if current_index >= deepest_error_index:
                            deepest_error_index = current_index
                        
                            if str(e) == "TERMINAL_MISMATCH" and terminals:
                                found = f"\"{tokens[current_index]}\"" if current_index < len(tokens) else "End of string"
                                clean_sym = symbol.strip("<>")
                                best_error_msg = (
                                    f"Where the error occurs: at token {current_index} ({found})\n"
                                    f"What was expected: {', '.join(terminals)}\n"
                                    f"Why the sentence is invalid: a {clean_sym} is expected here."
                                )
                            else:
                                best_error_msg = str(e)
                                
                        success = False
                        break
                
                if success:
                    return Node(symbol, temp_children), current_index
            
            if not best_error_msg or best_error_msg == "TERMINAL_MISMATCH":
                found = f"\"{tokens[index]}\"" if index < len(tokens) else "End of string"
                clean_sym = symbol.strip("<>")
                best_error_msg = (
                    f"Where the error occurs: at token {index} ({found})\n"
                    f"What was expected: {clean_sym}\n"
                    f"Why the sentence is invalid: a {clean_sym} is expected here."
                )
            
            raise Exception(best_error_msg)

        else:
            if index < len(tokens) and tokens[index] == symbol:
                return Node(symbol, value=tokens[index]), index + 1
            else:
                raise Exception("TERMINAL_MISMATCH")

def main():
    g_file = "grammar2.txt" 
    s_file = "sentences2.txt"

    if not os.path.exists(g_file):
        print(f"ERROR: This grammar file '{g_file}' is not found. The program finished.")
        return
    if not os.path.exists(s_file):
        print(f"ERROR: This sentence file '{s_file}' is not found. The program finished.")
        return

    parser = BNFParser(g_file)
    with open(s_file, "r", encoding="utf-8") as f:
        sentences = [line.strip() for line in f if line.strip()]

    if not sentences:
        print(f"ERROR: '{s_file}' file is empty. The sentences not found.")
        return

    for idx, s in enumerate(sentences):
        print("\n" + "="*60)
        print(f"INPUT: {s}")
        print("="*60)

        tokens = parser.tokenize(s)
        is_valid, tree, error_msg = parser.parse(tokens)

        if is_valid:
            print("STATUS: Valid")
            try:
                dot = tree.build_graph()
                filename = f"tree_output_{idx+1}"
                dot.render(filename, format='png', cleanup=True)
                print(f"PARSE TREE: The image created: {filename}.png")
            except Exception as e:
                print(f"\n[WARNING] Could not generate image: {e}")

            print("\nJSON REPRESENTATION:")
            json_output = {parser.start_symbol.strip("<>"): tree.to_dict()}
            print(json.dumps(json_output, indent=4, ensure_ascii=False))

        else:
            print("STATUS: Invalid")
            print(f"\nERROR:\n{error_msg}")

if __name__ == "__main__":
    main()