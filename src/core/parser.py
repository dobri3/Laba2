import re
from src.core.invariants import invariant_validation

def parse_input(input_string):

    
    pattern = r"""
        ^\s*        
        (\S+)  
        \s*
        (-\S+)?     
        \s*  
        (.*?) 
        \s*$
    """




    match = re.match(pattern, input_string, re.VERBOSE)

    if match:
            command = match.group(1)
            flag = match.group(2) or ""
            path = match.group(3).strip().split()
            
            flag = flag
            if len(path)==0:
                  cur_path = "."
                  dest_path=""
            elif len(path)==1:
                  cur_path = path[0]
                  dest_path=""
            elif len(path)==2:
                  cur_path = path[0]
                  dest_path = path[1]
            return invariant_validation(command, flag, cur_path, dest_path)