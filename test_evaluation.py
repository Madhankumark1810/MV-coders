from evaluator.evaluate import evaluate_answers


teacher_answers = {

    "Q1": {
        "max_marks": 5,
        "answer": "DBMS is software used to manage data."
    },

    "Q2": {
        "max_marks": 10,
        "answer": "Normalization reduces redundancy."
    }

}


student_answers = {

    "Q1": {
        "answer": "DBMS is a database management system used to manage data."
    },

    "Q2": {
        "answer": "Normalization reduces redundancy and improves integrity."
    }

}


results, total = evaluate_answers(
    teacher_answers,
    student_answers
)


print("\nQuestion-wise Results\n")

for question, value in results.items():

    print(question)
    print("Similarity Score :", value["similarity_score"])
    print("Marks Obtained   :", value["marks_obtained"])
    print("Maximum Marks    :", value["max_marks"])
    print()


print("Grand Total =", round(total, 2))