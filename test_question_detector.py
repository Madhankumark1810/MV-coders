from parser.question_detector import is_question


samples = [

    "Q1 Explain IoT",

    "Q-1 Explain MQTT",

    "Q01 Explain DBMS",

    "1. Define TCP",

    "1) Explain Python",

    "01. Explain Flask",

    "Question 1 What is AI?",

    "Question No.1 Explain OCR",

    "TCP is a transport protocol.",

    "This is an answer line."

]


for line in samples:

    print(line)
    print(is_question(line))
    print()