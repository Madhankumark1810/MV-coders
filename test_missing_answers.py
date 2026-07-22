from evaluator.missing_answers import find_missing_answers


teacher = {

    "Q1": {},
    "Q2": {},
    "Q3": {},
    "Q4": {}

}


student = {

    "Q1": {},
    "Q2": {},
    "Q4": {}

}


print(find_missing_answers(teacher, student))