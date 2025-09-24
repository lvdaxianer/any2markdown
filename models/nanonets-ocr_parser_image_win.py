from PIL import Image
from transformers import AutoTokenizer, AutoProcessor, AutoModelForImageTextToText

model_path = r"E:\my_project\any-to-markdown-py\models\nanonets\Nanonets-OCR-s"

model = AutoModelForImageTextToText.from_pretrained(
    model_path,
    torch_dtype="auto",
    device_map="auto",
    # attn_implementation="flash_attention_2"
    attn_implementation="eager"
)
model.eval()

tokenizer = AutoTokenizer.from_pretrained(model_path)
# processor = AutoProcessor.from_pretrained(model_path)
processor = AutoProcessor.from_pretrained(model_path, do_resize=True, size={"shortest_edge": 448, "longest_edge": 448})


def ocr_page_with_nanonets_s(image_path, model, processor, max_new_tokens=4096):
    prompt = """从上述文档中提取文本，就像你在自然阅读一样。"""
    image = Image.open(image_path)

    # 验证图像尺寸
    if image.width <= 0 or image.height <= 0:
        print(f"⚠️ 检测到无效尺寸({image.size}), 使用默认图像")
        image = Image.new("RGB", (448, 448), (255, 255, 255))

    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": [
            {"type": "image", "image": f"file://{image_path}"},
            {"type": "text", "text": prompt},
        ]},
    ]
    text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = processor(text=[text], images=[image], padding=True, return_tensors="pt")
    inputs = inputs.to(model.device)

    output_ids = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
    generated_ids = [output_ids[len(input_ids):] for input_ids, output_ids in zip(inputs.input_ids, output_ids)]

    output_text = processor.batch_decode(generated_ids, skip_special_tokens=True, clean_up_tokenization_spaces=True)
    return output_text[0]

image_path = r"E:\my_project\any-to-markdown-py\tests\images\iden001.jpg"
result = ocr_page_with_nanonets_s(image_path, model, processor, max_new_tokens=15000)
print(result)
