from parser.ocr_error_handler import correct_ocr_errors


samples = [

    "Ql Define DBMS",

    "Question l Explain TCP",

    "Q-O1 Explain IoT",

    "Qo1 Explain Python"

]


for text in samples:

    print("Before :", text)
    print("After  :", correct_ocr_errors(text))
    print()