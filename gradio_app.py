import gradio as gr
import re
from model_loader import ModelManager
from templates import construct_prompt
from semantic_merger import SemanticMerger
from postprocess import advanced_postprocess, check_keywords_existence, enforce_keyword_coverage

# Initialize managers
model_manager = ModelManager()
semantic_merger = None

def initialize_models():
    """Initialize models and semantic merger."""
    global semantic_merger
    success = model_manager.load_models()
    if success:
        try:
            print("Initializing semantic merger...")
            semantic_merger = SemanticMerger()
            return "✅ النماذج جاهزة! (AraGPT2, GPT2, mT5)"
        except Exception as e:
            print(f"⚠️ Error loading semantic merger: {e}")
            return f"⚠️ تحذير: {e}"
    return "❌ فشل تحميل النماذج."

def validate_keywords(k1, k2, k3):
    kws = [k1.strip(), k2.strip(), k3.strip()]
    if any(not k for k in kws):
        return False, "يرجى إدخال ثلاث كلمات مفتاحية."
    arabic_pattern = r'[\u0600-\u06FF]'
    for kw in kws:
        if not re.search(arabic_pattern, kw):
            return False, f"الكلمة '{kw}' لا تحتوي على أحرف عربية."
    return True, None

def generate_text(k1, k2, k3):
    valid, error = validate_keywords(k1, k2, k3)
    if not valid:
        return error, ""
    
    if semantic_merger is None:
        return "⚠️ لم يتم تحميل نظام الدمج بعد. يرجى الانتظار...", ""
    
    keywords = [k1, k2, k3]
    prompt = construct_prompt(keywords)
    
    # Try multiple times to ensure keyword coverage
    max_attempts = 3
    best_output = ""
    best_keyword_count = 0
    
    for attempt in range(max_attempts):
        print(f"🔄 Attempt {attempt + 1}/{max_attempts}: Generating from AraGPT2-Medium, GPT2-Small, and mT5-Small...")
        model_outputs = model_manager.generate_all_models(prompt)
        
        # Merge using semantic merger
        merged_text = semantic_merger.merge_outputs(model_outputs, keywords=keywords)
        
        # Post-process
        final_text = advanced_postprocess(merged_text)
        
        # If merged text is empty or too short, use AraGPT2 directly as fallback
        if not final_text or len(final_text.split()) < 10:
            print("⚠️ Semantic merge produced short output, using AraGPT2 primary...")
            final_text = model_outputs.get("aragpt2", "")
            final_text = advanced_postprocess(final_text)
        
        # Enforce keyword coverage
        final_text = enforce_keyword_coverage(final_text, keywords)
        
        # Check keyword coverage
        found_keywords = check_keywords_existence(final_text, keywords)
        keyword_count = len(found_keywords)
        
        print(f"📊 Found {keyword_count}/3 keywords: {found_keywords}")
        
        # If we found all keywords, use this output
        if keyword_count == 3:
            keyword_status = f"✅ جميع الكلمات موجودة: {', '.join(found_keywords)}"
            return final_text, keyword_status
        
        # Otherwise, keep track of best attempt
        if keyword_count > best_keyword_count:
            best_keyword_count = keyword_count
            best_output = final_text
    
    # Use best output, but try one more time with keyword enforcement
    if best_keyword_count < 3 and best_output:
        print("⚠️ Not all keywords found, applying aggressive keyword enforcement...")
        best_output = enforce_keyword_coverage(best_output, keywords, aggressive=True)
        found_keywords = check_keywords_existence(best_output, keywords)
        keyword_status = f"الكلمات الموجودة: {', '.join(found_keywords)}" if found_keywords else "⚠️ لم يتم العثور على كلمات مفتاحية."
        if len(found_keywords) < 3:
            keyword_status += f" (تم العثور على {len(found_keywords)}/3)"
    else:
        found_keywords = check_keywords_existence(best_output, keywords)
        keyword_status = f"الكلمات الموجودة: {', '.join(found_keywords)}" if found_keywords else "⚠️ لم يتم العثور على كلمات مفتاحية."
    
    return best_output if best_output else "لم يتم توليد نص مناسب، حاول مرة أخرى.", keyword_status

# -------------------------------
with gr.Blocks(title="مكتوب - توليد النصوص العربية") as app:
    gr.Markdown("# مكتوب ✨\nنظام لتوليد فقرات عربية مترابطة انطلاقاً من ثلاث كلمات مفتاحية.\n\n**البنية المعمارية:** AraGPT2-Medium (50%) + GPT2-Small (30%) + mT5-Small (20%)")
    k1_input = gr.Textbox(label="الكلمة الأولى", placeholder="مثال: التعليم")
    k2_input = gr.Textbox(label="الكلمة الثانية", placeholder="مثال: التنمية")
    k3_input = gr.Textbox(label="الكلمة الثالثة", placeholder="مثال: المجتمع")
    generate_btn = gr.Button("✨ توليد النص")
    output_text = gr.Textbox(label="النص المولّد", lines=8)
    keywords_status = gr.Textbox(label="حالة الكلمات", interactive=False)
    status = gr.Textbox(visible=False)
    app.load(initialize_models, outputs=[status])
    generate_btn.click(generate_text, inputs=[k1_input, k2_input, k3_input], outputs=[output_text, keywords_status])

    gr.Examples([
        ["الذكاء الاصطناعي", "التكنولوجيا", "المستقبل"],
        ["الطاقة الشمسية", "المناخ", "البيئة"],
        ["التعليم", "التنمية", "المجتمع"],
        ["الصحة", "الوقاية", "الرعاية"],
        ["الاقتصاد", "الاستثمار", "النمو"]
    ], inputs=[k1_input, k2_input, k3_input])

if __name__ == "__main__":
    print("🚀 Starting Maktoob - Multi-Model Architecture")
    app.launch(server_name="127.0.0.1", server_port=7860)