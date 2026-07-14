# test_rewriter.py
import sys

def improve_resume_line(line):
    if not line:
        return "Please enter a line"
    
    original = line
    line_lower = line.lower()
    
    # Simple improvement
    improved = "Developed " + line_lower + " successfully"
    improved = improved[0].upper() + improved[1:]
    
    return improved

# Test
test_line = "worked on a project"
result = improve_resume_line(test_line)

# Force output
sys.stdout.write("=" * 40 + "\n")
sys.stdout.write("TEST RESULT:\n")
sys.stdout.write("=" * 40 + "\n")
sys.stdout.write("Original: " + test_line + "\n")
sys.stdout.write("Improved: " + result + "\n")
sys.stdout.write("=" * 40 + "\n")
sys.stdout.flush()