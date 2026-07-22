from parser.answer_parser import (
    split_questions,
    create_dictionary
)


sample_text = """

Q1 Define DBMS

DBMS is a database management system.

Q2 Explain Normalization

Normalization reduces redundancy and improves data integrity.

"""


question_blocks = split_questions(sample_text)

result = create_dictionary(question_blocks)


print(result)