from parser.answer_parser import smart_parse


sample_text = """

Q1 Define DBMS

DBMS is a database management system.

Q2 Explain Normalization

Normalization reduces redundancy and improves data integrity.

"""


result = smart_parse(sample_text)

print(result)