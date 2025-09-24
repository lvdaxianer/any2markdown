# 安装: pip install docx2pdf
from docx2pdf import convert

input_path = r"/uinnova/deploy/knowledge-platform-server/uploadFileTmpDir/public/29486175507243009968514.docx"
convert(input_path=input_path, output_path=r"/uinnova/deploy/py-server/output/to_pdf/file_9620_1755072432233")  # 转换单个文件