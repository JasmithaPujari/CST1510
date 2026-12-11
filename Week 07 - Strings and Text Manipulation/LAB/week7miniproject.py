"""
RECORD CHECK  -  my version
===========================

Name  :
Lane  : IT      (delete two)
Date  :

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

# =================================================================== FUNCTIONS
# 1. Write parse_line(raw_line) that cleans and parses one raw, messy line
#    into a dict. Handle inconsistent spacing and case - that is the whole
#    point of this week.
#
#    Typical and above: also write status_of(...), shaped for your lane
#    (e.g. OVER LIMIT / WARNING / OK, or FLAGGED / OK). Give both a
#    one-line docstring.

# your function(s) go here
def parse_line(raw_line): 
    """parses one raw messy line into a clean dictionary"""
    line = raw_line.strip()   # removes the  spaces around the word
    hostname_part, rest = line.split(",", 1) # this splits only for the first comma cause of 1
    hostname = hostname_part.strip().lower()# no spaces and the hostname is put into a lowercase

    fields = {}  #empty dictionary
    for piece in rest.split(","):  #this time it splits evry comma 
        key, value = piece.split("=")#splits it at "="
        fields[key.strip().lower()] = float(value.strip())  #stores the value as float

    return {"hostname": hostname, "used": fields["used"], "total": fields["total"]} #returns the dictionary


def status_of(used, total, warning_at=90):
    """its the status of data usage, it can either be overlimit, warnign or its okay"""  
    percent = (used / total) * 100 # calculates the percentage
    if percent >= 100: #if its more than 100, overlimit, if its at 90 its a warning, then if its less than 90 is okay
        return "OVER LIMIT"
    elif percent >= warning_at:                  
        return "WARNING"
    else:                                      
        return "OK"

# ====================================================================== INPUT
raw_records = [] # empty list 
with open("my_rawlines.txt") as f:# opens the file 
    for line in f:# goes through each line at a time
        raw_records.append(line) 

# =============================================================== PROCESS + OUTPUT

record_count = 0  # counting the records I parsed
flagged_count = 0  # counts how many are not ok

for raw_record in raw_records: # takes each raw line one by one
    record = parse_line(raw_record) # cleans it
    status = status_of(record["used"], record["total"])   # workign out the status of the data usage
    print(record, status)# prints the dictionary and its status

    record_count += 1 # counting how many records 
    if status != "OK": # counts the no. of records which is not ok as flagges 
        flagged_count += 1                      
print(f"{record_count} records, {flagged_count} flagged") # one-line summary

# ==========================================================================
# 4. Before you finish:
#
#    [ ] Run it against at least 5 genuinely messy raw records
#    [ ] Run it with a value that will not convert to a number - write the
#        error down
#    [ ] Check every function does one job, with a docstring
