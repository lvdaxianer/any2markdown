from pdf2image import convert_from_path

output_folder = r"E:\my_project\any2markdown\output\to_images"
pdf_path = r"E:\my_project\any2markdown\doc\222.pdf"
poppler_path = r"E:\software\poppler-24.08.0\Library\bin"
import time

start = time.time()
images = convert_from_path(
    pdf_path=pdf_path, 
    dpi=50,           # 分辨率
    output_folder=output_folder,
    poppler_path=poppler_path,
    fmt="jpg"
)

print(time.time() - start)
