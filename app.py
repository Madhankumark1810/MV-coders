from flask import Flask, render_template, request
import os

# OCR Modules
from ocr.image_ocr import extract_text
from ocr.pdf_ocr import extract_text_from_pdf

# Smart Parser
from parser.answer_parser import smart_parse

# AI Evaluation
from evaluator.evaluate import evaluate_answers

# Missing / Extra Answers
from evaluator.missing_answers import find_missing_answers
from evaluator.extra_answers import find_extra_answers


# ------------------------------------
# Initialize Flask App
# ------------------------------------

app = Flask(__name__)


# Create upload folders if they don't exist
os.makedirs("uploads/student_answers", exist_ok=True)
os.makedirs("uploads/answer_keys", exist_ok=True)


# ------------------------------------
# Home Page
# ------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ------------------------------------
# Upload Route
# ------------------------------------

@app.route("/upload", methods=["POST"])
def upload_files():

    # Get uploaded files
    student_file = request.files["student_file"]
    teacher_file = request.files["teacher_file"]

    # ------------------------------------
    # Save Uploaded Files
    # ------------------------------------

    student_path = os.path.join(
        "uploads/student_answers",
        student_file.filename
    )

    teacher_path = os.path.join(
        "uploads/answer_keys",
        teacher_file.filename
    )

    student_file.save(student_path)
    teacher_file.save(teacher_path)

    # ------------------------------------
    # OCR Processing
    # ------------------------------------

    # Student File
    if student_file.filename.lower().endswith(".pdf"):
        student_text = extract_text_from_pdf(student_path)
    else:
        student_text = extract_text(student_path)

    # Teacher File
    if teacher_file.filename.lower().endswith(".pdf"):
        teacher_text = extract_text_from_pdf(teacher_path)
    else:
        teacher_text = extract_text(teacher_path)

    # ------------------------------------
    # Print OCR Output
    # ------------------------------------

    print("\n========== STUDENT TEXT ==========\n")
    print(student_text)

    print("\n========== TEACHER TEXT ==========\n")
    print(teacher_text)

    # ------------------------------------
    # Smart Parsing
    # ------------------------------------

    student_dict = smart_parse(student_text)
    teacher_dict = smart_parse(teacher_text)

    # ------------------------------------
    # Print Parsed Dictionaries
    # ------------------------------------

    print("\n========== STUDENT DICTIONARY ==========\n")
    print(student_dict)

    print("\n========== TEACHER DICTIONARY ==========\n")
    print(teacher_dict)

    # ------------------------------------
    # Missing Answers
    # ------------------------------------

    missing_questions = find_missing_answers(
        teacher_dict,
        student_dict
    )

    # ------------------------------------
    # Extra Answers
    # ------------------------------------

    extra_questions = find_extra_answers(
        teacher_dict,
        student_dict
    )

    # ------------------------------------
    # AI Evaluation
    # ------------------------------------

    result, grand_total = evaluate_answers(
        teacher_dict,
        student_dict
    )

    # ------------------------------------
    # Print Evaluation Results
    # ------------------------------------

    print("\n========== EVALUATION RESULT ==========\n")
    print(result)

    print("\n========== GRAND TOTAL ==========\n")
    print(grand_total)

    print("\n========== MISSING ANSWERS ==========\n")
    print(missing_questions)

    print("\n========== EXTRA ANSWERS ==========\n")
    print(extra_questions)

    # ------------------------------------
    # Render Results Page
    # ------------------------------------

    return render_template(
        "results.html",
        results=result,
        grand_total=grand_total,
        missing_questions=missing_questions,
        extra_questions=extra_questions
    )


# ------------------------------------
# Run Flask App
# ------------------------------------

if __name__ == "__main__":
    app.run(debug=True)