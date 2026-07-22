from ocr.image_ocr import extract_text


# Path of the image
image_path = "uploads/student_answers/test.jpg"


text = extract_text(image_path)


print("\nExtracted Text:\n")
print(text)