import re

def tokenize(html_string):
    tokens = []
    i = 0
    line = 1
    length = len(html_string)

    while i < length:
        char = html_string[i]

      
        if char == '\n':
            line += 1
            i += 1
            continue

      
        if html_string.startswith("<!--", i):
            end_idx = html_string.find("-->", i + 4)
            if end_idx == -1:
                tokens.append({"type": "MALFORMED", "line": line})
                break

            end = end_idx + 3 
            tokens.append({
                "type": "COMMENT",
                "content": html_string[i + 4:end_idx],
                "line": line,         
            })
            line += html_string.count('\n', i, end)
            i = end

      
        elif char == '<':
            in_quote = None
            j = i + 1
            while j < length:
                if html_string[j] in ('"', "'"):
                    if in_quote is None:
                        in_quote = html_string[j]
                    elif in_quote == html_string[j]:
                        in_quote = None
                elif html_string[j] == '>' and in_quote is None:
                    break
                j += 1

            if j == length:
                tokens.append({"type": "MALFORMED", "line": line})
                break

            tag_content = html_string[i + 1:j].strip()

            if tag_content.upper().startswith("!DOCTYPE"):
                tokens.append({
                    "type": "DOCTYPE",
                    "content": tag_content[len("!DOCTYPE"):].strip(),
                    "line": line,
                })
            elif tag_content.startswith("/"):
                name = tag_content[1:].strip().split()[0].lower() if tag_content[1:].strip() else ""
                if name:
                    tokens.append({"type": "CLOSE", "name": name, "line": line})
                else:
                    tokens.append({"type": "MALFORMED", "line": line})
            else:
               
                name = re.split(r'[\s/]', tag_content, maxsplit=1)[0].lower()
                if name:
                    tokens.append({
                        "type": "OPEN",
                        "name": name,
                        "attrs": tag_content[len(name):].strip().rstrip('/').strip(),
                        "self_closing": tag_content.endswith('/'),
                        "line": line,
                    })
                else:
                    tokens.append({"type": "MALFORMED", "line": line})

            line += html_string.count('\n', i, j + 1)
            i = j + 1

    
        else:
            next_tag = html_string.find('<', i)
            if next_tag == -1:
                next_tag = length

            text_content = html_string[i:next_tag]
            if text_content.strip():
                tokens.append({
                    "type": "TEXT",
                    "content": text_content.strip(),
                    "line": line,
                })

            line += text_content.count('\n')
            i = next_tag

    return tokens


