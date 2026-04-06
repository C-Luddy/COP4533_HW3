import sys
PreviousResults = {}

def find_subsequence(str_a, str_b, values):
    if (str_a, str_b) in PreviousResults:
        return PreviousResults[(str_a, str_b)]
    if str_a == "" or str_b == "":
        PreviousResults[(str_a, str_b)] = ("", 0)
        return ("", 0)

    best_seq = ""
    best_value = 0

    for i in range(len(str_a)):
        seq, value = find_subsequence(str_a[i+1:], str_b, values)
        if value > best_value:
            best_seq = seq
            best_value = value
    
    idx = -1
    for i in range(len(str_b)):
        if str_b[i] == str_a[0]:
            idx = i
            break

    if idx != -1:
        seq, value = find_subsequence(str_a[1:], str_b[idx+1:], values)
        seq = str_a[0] + seq
        value += values[str_a[0]]
        if value > best_value:
            best_seq = seq
            best_value = value

    PreviousResults[(str_a, str_b)] = (best_seq, best_value)
    return (best_seq, best_value)

def main():
    values = {}
    str_a = ""
    str_b = ""
    file_path = input("File path to input file: ")
    with open(file_path, 'r') as file:
        line1 = file.readline().strip().split(" ")
        values_size = int(line1[0])
        for i in range(values_size):
            line = file.readline().strip().split(" ")
            char = line[0]
            value = int(line[1])
            values[char] = value
        str_a = file.readline().strip()
        str_b = file.readline().strip()
    seq, value = find_subsequence(str_a, str_b, values)
    print(f"Optimal Value: {value}\nPossible Solution: {seq}")

    output_file_path = file_path[:-2]+"out"
    with open(output_file_path, 'w') as file:
        file.write(f"Optimal Value: {value}\n")
        file.write(f"Possible Solution: {seq}")


if __name__ == "__main__":
    main()
