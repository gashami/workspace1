
import sys
import re

pattern = 'Fred'
regexp = re.compile(pattern)

for line in sys.stdin:
    result = regexp.search(line)
    if result:
        sys.stdout.write(line)
        
     

