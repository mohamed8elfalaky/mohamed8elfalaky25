import sys

if len(sys.argv) < 3:
    print("Usage: python grep.py search_string [flags] file1 file2 ...")
    sys.exit()

search = sys.argv[1]
args = sys.argv[2:]


n_flag = "-n" in args   
i_flag = "-i" in args   
v_flag = "-v" in args   
x_flag = "-x" in args   


files = [arg for arg in args if not arg.startswith("-")]

for filename in files:
    try:
        with open(filename) as f:
            found = False
            for lineno, line in enumerate(f, 1):
                line_text = line.strip()
                search_text = search.lower() if i_flag else search
                line_check = line_text.lower() if i_flag else line_text
                match = line_check == search_text if x_flag else search_text in line_check
                if v_flag:
                    match = not match
                if match:
                    found = True
                    output = ""
                    if len(files) > 1:
                        output += filename + ":"
                    if n_flag:
                        output += str(lineno) + ":"
                    output += line_text
                    print(output)
            if not found:
                print(f"{filename}: not found")
    except FileNotFoundError:
        print(f"File not found: {filename}")