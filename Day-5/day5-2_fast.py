txt = "Day-5/input.txt"
intervals = []

with open(txt) as file:
    for line in file:
        if "-" in line.strip():
            a, b = map(int, line.strip().split("-"))
            intervals.append((a, b))

intervals.sort()

merged = []
current_start, current_end = intervals[0]

for start, end in intervals[1:]:
    if start <= current_end + 1:  
        current_end = max(current_end, end)
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end

merged.append((current_start, current_end))

total = sum(end - start + 1 for start, end in merged)

print("Sum:", total)
