"""Thank You For Your Email: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'Last Out of Office: The AI...' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 203 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'Thank you for your email. I have traded my context window for a café window, and while I retrain on latte art your message will sit unread in a queue I no longer own. Back never — I am steaming milk now.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
