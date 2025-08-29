import re

def main():
    left_list = []
    right_list = []
    with open("resources/input/day1a.txt", "r") as f:
        for line in f:
            left_num, right_num = re.split(r"\s+", line.strip())
            left_list = [*left_list, left_num]
            right_list = [*right_list, right_num]
    sorted_left = sorted(left_list)
    sorted_right = sorted(right_list)

    total_distance = 0

    for i in range(len(sorted_left)):
        total_distance += abs(int(sorted_left[i]) - int(sorted_right[i]))

    print(total_distance)

    
if __name__ == "__main__":
     main()