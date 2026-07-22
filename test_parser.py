from parser.answer_parser import parse_answers


sample_text = """

Q1 Define DBMS

DBMS is a database management system used to manage data.


Q2 Explain Normalization

Normalization reduces redundancy and improves data integrity.

"""


result = parse_answers(sample_text)

print(result)