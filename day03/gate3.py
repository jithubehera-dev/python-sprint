# CODE SPECIFICATION
def parse_and_grade(raw_record, bonus=5):
    parts = raw_record.split("|")
    clean_name = parts[0].strip().title()
    cleaned_score = int(parts[1])
    final_score = cleaned_score + bonus

    if final_score >= 90:
        grade = "A"
    elif final_score >= 75 and final_score < 90:
        grade = "B"
    elif final_score >= 50 and final_score < 75:
        grade = "C"
    else:
        grade = "F"
    return clean_name , final_score , grade

def exam_summary(raw_record, bonus=5):
    clean_name, final_score, grade = parse_and_grade(raw_record,bonus)
    if grade != "F" and not final_score < 75:
        status = "Merit pass"
    elif grade != "F":
        status= "Standard Pass"
    else:
        status = "Retake Required"
    return f" Name:{clean_name} | Score: {final_score} | Grade: {grade} | Status: {status}"

print(exam_summary("   kAvYa nAiR | 85   "))
print(exam_summary("  rOhAn | 89 ", 0))
print(exam_summary("  mEeRa | 45 ", 5))
print(exam_summary("  aMiT | 44 ", 5))
