from tokenizer import tokenize
from stack import Stack

VOID_ELEMENTS = {"br", "hr", "img", "meta", "link", "input"}

def validate_html(html_string):
    tokens = tokenize(html_string)
    
   
    doctype_seen = False
    html_seen = False
    head_seen = False
    body_seen = False
    
    for t in tokens:
        if t["type"] == "MALFORMED":
            return f"Line {t['line']}: Malformed or unfinished markup."
            
        if t["type"] == "DOCTYPE":
            if doctype_seen:
                return f"Line {t['line']}: Multiple DOCTYPE declarations."
            if html_seen or head_seen or body_seen:
                return f"Line {t['line']}: DOCTYPE must appear before the root element."
            doctype_seen = True
            
        elif t["type"] == "OPEN" and t["name"] == "html":
            if html_seen:
                return f"Line {t['line']}: Multiple <html> roots."
            if not doctype_seen:
                return f"Line {t['line']}: <html> must be preceded by <!DOCTYPE html>."
            html_seen = True
            
        elif t["type"] == "OPEN" and t["name"] == "head":
            if not html_seen:
                return f"Line {t['line']}: <head> must be inside <html>."
            if head_seen or body_seen:
                return f"Line {t['line']}: <head> must appear exactly once, before <body>."
            head_seen = True
            
        elif t["type"] == "OPEN" and t["name"] == "body":
            if not html_seen:
                return f"Line {t['line']}: <body> must be inside <html>."
            if body_seen:
                return f"Line {t['line']}: Multiple <body> elements."
            if not head_seen:
                return f"Line {t['line']}: <body> must appear after <head>."
            body_seen = True

    
    if not doctype_seen:
        return "Missing <!DOCTYPE html>."
    if not html_seen:
        return "Missing <html> root."
    if not head_seen:
        return "Missing <head>."
    if not body_seen:
        return "Missing <body>."

   
    stack = Stack()
    
    for t in tokens:
        if t["type"] == "OPEN":
            
            if t["name"] in VOID_ELEMENTS or t.get("self_closing"):
                continue

            stack.push((t["name"], t["line"]))

        elif t["type"] == "CLOSE":
            if stack.is_empty():
                return f"Line {t['line']}: Unexpected closing tag </{t['name']}>."

            top_name, top_line = stack.peek()
            if top_name != t["name"]:
                return f"Line {t['line']}: Expected </{top_name}>, found </{t['name']}>."

            stack.pop()

    
    if not stack.is_empty():
        top_name, top_line = stack.peek()
        return f"Line {top_line}: Unclosed tag <{top_name}>."

    return "Valid HTML under the assignment rules."