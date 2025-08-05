#grade average calculator
def calculate_average(scores):
    total = sum(scores)
    average = total / len(scores)
    return average
def get_letter_grade(average):
    if average >= 90:
        letter_grade = "A"
        return (letter_grade)
    elif average >= 80:
        letter_grade = "B"
        return (letter_grade)
    elif average >= 70:
        letter_grade = "C"
        return (letter_grade)
    elif average >= 60:
        letter_grade = "D"
        return (letter_grade)
    else:
        letter_grade = "F"
        return (letter_grade)

def main():
    scores = []
    while True:
        num_tests = int(input("How many test scores? "))
        break
    count = 0
    while count < num_tests:
        score = int(input("Enter score # "))
        scores.append(score)
        count += 1
    average = calculate_average(scores)
    letter = get_letter_grade(average)
    print(f"Average score: {average}\nAverage letter grade: {letter}")

main()

