import subprocess
import sys

def convert_docx_to_pdf(docx_path, output_folder):
    """
    将 DOCX 转换为 PDF（Linux 兼容方案）
    :param docx_path: 输入的 .docx 文件路径（完整路径）
    :param output_folder: 输出 PDF 的目录
    """
    cmd = [
        'libreoffice', '--headless', '--convert-to', 'pdf',
        '--outdir', output_folder, docx_path
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        subprocess.run(
           cmd,
            # capture_output=True,
            text=True,
            check=True,
            # 关键设置：不使用capture_output，并指定stdout/stderr
            stdout=sys.stdout,  # 实时输出到控制台
            stderr=sys.stderr,  # 实时输出错误到控制台
        )
        return True
    except subprocess.CalledProcessError as e:
        error_msg = f"""
        命令执行失败!
        命令: {e.cmd}
        返回码: {e.returncode}
        错误输出:
        {e.stderr}
        """
        print(error_msg)
        return False

# 示例用法
convert_docx_to_pdf(
    docx_path="//uinnova//deploy//knowledge-platform-server//uploadFileTmpDir//public//29486175507243009968514.docx",
    output_folder="/uinnova/deploy/py-server/output/to_pdf/file_9620_1755072432233"
)