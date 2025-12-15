from ocr_engine.paddle_engine import run_ocr

text1 = run_ocr("test6.jpg", output_dir="output_test")
text2 = run_ocr("test5.jpg", output_dir="output_test")
text3 = run_ocr("test4.jpg", output_dir="output_test")

print("TESTO ESTRATTO1:")
print(text1)
print("TESTO ESTRATTO2:")
print(text2)
print("TESTO ESTRATTO3:")
print(text3)
