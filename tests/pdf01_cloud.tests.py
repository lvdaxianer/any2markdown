from pdf2image import convert_from_path

output_folder = r"/uinnova/deploy/py-server/output"
pdf_path = r"/uinnova/deploy/py-server/docs/222.pdf"
poppler_path = r"E:\software\poppler-24.08.0\Library\bin"
import time

start = time.time()
images = convert_from_path(
    pdf_path=pdf_path, 
    dpi=50,           # 分辨率
    output_folder=output_folder,
    fmt="jpg"
)

print(time.time() - start)
