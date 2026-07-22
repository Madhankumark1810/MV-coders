from parser.question_normalizer import normalize_question_number


samples = [

    "Q1 Explain IoT",
    "Q-1 Explain MQTT",
    "Q01 Explain DBMS",
    "1. Define TCP",
    "1) Explain Python",
    "01. Explain Flask",
    "Question 1 What is AI?",
    "Question No.1 Explain OCR"

]


for line in samples:

    print(line)
    print(normalize_question_number(line))
    print()