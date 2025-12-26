
import sys
import re

pattern = 'Fred'
regexp = re.compile(pattern, re.I)

for line in sys.stdin:
    result = regexp.search(line)
    if result:
        sys.stdout.write(line)
        
     

