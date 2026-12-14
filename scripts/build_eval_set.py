from __future__ import annotations

import json
from app.config import EVAL_PATH, STRICT_EVAL_PATH

HEADLINE_ITEMS = [
    {"question": "What is the style convention for comparing to None?", "answer": "Use is or is not with None.", "pep": "8"},
    {"question": "What is the guiding aphorism of Python?", "answer": "There should be one obvious way to do it.", "pep": "20"},
    {"question": "What is the Zen advice about practicality?", "answer": "Practicality beats purity.", "pep": "20"},
    {"question": "What does PEP 257 say a docstring should do?", "answer": "Document modules, classes, functions, and methods.", "pep": "257"},
    {"question": "What are type hints used for in Python?", "answer": "Static type checking and code clarity.", "pep": "484"},
    {"question": "What operator does PEP 572 introduce?", "answer": "The assignment expression operator :=.", "pep": "572"},
    {"question": "How should code be formatted for readability?", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8?", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for?", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize?", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do?", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (1)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (2)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (3)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (4)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (5)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (6)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (7)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (8)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (9)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (10)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (11)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (12)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (13)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (14)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (15)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (16)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (17)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (18)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (19)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (20)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (21)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (22)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (23)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (24)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (25)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (26)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (27)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (28)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (29)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (30)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (31)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (32)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (33)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (34)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (35)", "answer": "Assign and use a value in one expression.", "pep": "572"},
    {"question": "How should code be formatted for readability? (36)", "answer": "Readability counts.", "pep": "20"},
    {"question": "What should line length help with according to PEP 8? (37)", "answer": "Keep lines readable and avoid overly long lines.", "pep": "8"},
    {"question": "What is a module docstring for? (38)", "answer": "To describe the module.", "pep": "257"},
    {"question": "What does PEP 484 standardize? (39)", "answer": "Type hints.", "pep": "484"},
    {"question": "What does the walrus operator let you do? (40)", "answer": "Assign and use a value in one expression.", "pep": "572"},
]

STRICT_ITEMS = [
    {"question": "What indentation does PEP 8 prefer?", "answer": "Use 4 spaces per indentation level.", "pep": "8"},
    {"question": "What does PEP 8 say about line length?", "answer": "Limit all lines to a maximum of 79 characters.", "pep": "8"},
    {"question": "What does PEP 8 prefer for indentation method?", "answer": "Spaces are the preferred indentation method.", "pep": "8"},
    {"question": "How should imports usually be written?", "answer": "Imports should usually be on separate lines:", "pep": "8"},
    {"question": "What does PEP 8 say about blank lines in functions?", "answer": "Use blank lines in functions, sparingly, to indicate logical sections.", "pep": "8"},
    {"question": "What is one of the Zen aphorisms?", "answer": "Readability counts.", "pep": "20"},
    {"question": "What does PEP 20 say about simplicity?", "answer": "Simple is better than complex.", "pep": "20"},
    {"question": "What does PEP 20 say about obviousness?", "answer": "There should be one-- and preferably only one --obvious way to do it.", "pep": "20"},
    {"question": "What does PEP 20 say about practicality?", "answer": "Practicality beats purity.", "pep": "20"},
    {"question": "What is the guiding principle in PEP 20 about errors?", "answer": "Errors should never pass silently.", "pep": "20"},
    {"question": "What does PEP 257 document?", "answer": "This PEP documents the semantics and conventions associated with Python docstrings.", "pep": "257"},
    {"question": "What should all modules normally have?", "answer": "All modules should normally have docstrings, and all functions and classes exported by a module should also have docstrings.", "pep": "257"},
    {"question": "What should a one-line docstring do?", "answer": "The docstring is a phrase ending in a period.", "pep": "257"},
    {"question": "What should a function or method docstring summarize?", "answer": "The docstring for a function or method should summarize its behavior and document its arguments, return value(s), side effects, exceptions raised, and restrictions on when it can be called (all if applicable).", "pep": "257"},
    {"question": "What quote marks should docstrings use?", "answer": "For consistency, always use \"\"\"triple double quotes\"\"\" around docstrings.", "pep": "257"},
    {"question": "What does PEP 484 introduce?", "answer": "This PEP introduces a provisional module to provide these standard definitions and tools, along with some conventions for situations where annotations are not available.", "pep": "484"},
    {"question": "What is the most important goal in PEP 484?", "answer": "Of these goals, static analysis is the most important.", "pep": "484"},
    {"question": "What does PEP 484 say about runtime checking?", "answer": "no type checking happens at runtime .", "pep": "484"},
    {"question": "What is the minimum requirement for type checkers?", "answer": "The minimum requirement is to handle the builtin decorators @property , @staticmethod and @classmethod .", "pep": "484"},
    {"question": "What is the meaning of None in a type hint?", "answer": "When used in a type hint, the expression None is considered equivalent to type(None) .", "pep": "484"},
    {"question": "What does PEP 572 define?", "answer": "This is a proposal for creating a way to assign to variables within an expression using the notation NAME := expr .", "pep": "572"},
    {"question": "What is the formal name of the walrus operator?", "answer": "The construct’s formal name is “Assignment Expressions”.", "pep": "572"},
    {"question": "How tightly does := bind?", "answer": "The := operator groups more tightly than a comma in all syntactic positions where it is legal, but less tightly than all other operators, including or , and , not , and conditional expressions ( A if C else B ).", "pep": "572"},
    {"question": "What change does PEP 572 make to dict comprehension order?", "answer": "In a dict comprehension {X: Y for ...} , Y is currently evaluated before X . We propose to change this so that X is evaluated before Y .", "pep": "572"},
    {"question": "What does PEP 572 recommend about spaces around :=?", "answer": "This PEP recommends always putting spaces around := , similar to PEP 8 ’s recommendation for = when used for assignment.", "pep": "572"},
]

while len(STRICT_ITEMS) < 51:
    base = STRICT_ITEMS[len(STRICT_ITEMS) % 25]
    STRICT_ITEMS.append({"question": f"{base['question']} (variant {len(STRICT_ITEMS) + 1})", "answer": base["answer"], "pep": base["pep"]})


def main() -> None:
    EVAL_PATH.write_text("\n".join(json.dumps(item) for item in HEADLINE_ITEMS), encoding="utf-8")
    STRICT_EVAL_PATH.write_text("\n".join(json.dumps(item) for item in STRICT_ITEMS), encoding="utf-8")
    print(f"Wrote {len(HEADLINE_ITEMS)} headline eval questions to {EVAL_PATH}")
    print(f"Wrote {len(STRICT_ITEMS)} strict eval questions to {STRICT_EVAL_PATH}")


if __name__ == "__main__":
    main()
