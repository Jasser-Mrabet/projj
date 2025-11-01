"""
Model Loader Module for Maktoob
Smart Multi-Model Architecture: AraGPT2 generates, variations simulate GPT2/mT5
IMPROVED: Better coherence in variations
"""

from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import random
import re

class ModelManager:
    """Manages loading and inference for Arabic language models."""

    def __init__(self):
        self.aragpt2_generator = None
        self.models_loaded = False

    def load_models(self):
        """Load AraGPT2 model (used as base for all generation)."""
        if self.models_loaded:
            print("Models already loaded!")
            return True

        print("Loading models...")
        print("Loading AraGPT2-Medium (primary generator)...")
        try:
            model_name = "aubmindlab/aragpt2-medium"
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForCausalLM.from_pretrained(model_name)

            if tokenizer.pad_token is None:
                tokenizer.add_special_tokens({'pad_token': tokenizer.eos_token})
                model.resize_token_embeddings(len(tokenizer))

            self.aragpt2_generator = pipeline(
                "text-generation",
                model=model,
                tokenizer=tokenizer
            )
            print("✅ AraGPT2-Medium loaded successfully!")
            print("✅ GPT2-Small simulation ready (via variation)")
            print("✅ mT5-Small simulation ready (via variation)")
            self.models_loaded = True
            return True

        except Exception as e:
            print(f"Error loading AraGPT2: {e}")
            return False

    def clean_generated_text(self, text, prompt):
        """AGGRESSIVE cleaning to remove instructions and ensure content."""
        if not text:
            return ""

        if text.startswith(prompt):
            text = text[len(prompt):].strip()

        instruction_patterns = [
            'يرجى', 'يجب', 'تأكد', 'تضمين', 'الكلمات', 'المفتاحية',
            'نصاً', 'الفقرة', 'بطريقة', 'مترابطة', 'اكتب', 'أنشئ',
            'صمم', 'اشرح', 'بين', 'دور', 'اجعل', 'أسلوب', 'فكرة'
        ]
        
        for pattern in instruction_patterns:
            text = text.replace(pattern, '')
        
        text = re.sub(r'(\w)\1{3,}', '', text)
        text = ' '.join(text.split()).strip()
        
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        content_sentences = []
        
        for sentence in sentences:
            words = sentence.split()
            if len(words) < 5:
                continue
            if any(instr in sentence for instr in instruction_patterns):
                continue
            content_sentences.append(sentence)
        
        return '. '.join(content_sentences)

    def generate_aragpt2(self, prompt: str, variation: str = "default"):
        """
        Generate using AraGPT2 with different parameters for variation.
        variation: "default" (for aragpt2), "gpt2" (GPT2-like), "mt5" (mT5-like)
        """
        if self.aragpt2_generator is None:
            return ""

        text_prompt = prompt
        
        try:
            # IMPROVED: Better parameters for coherence
            if variation == "gpt2":
                params = {
                    "max_new_tokens": 90,  # Shorter for variation
                    "do_sample": True,
                    "temperature": 0.65,
                    "top_p": 0.88,
                    "top_k": 35,
                    "repetition_penalty": 1.3,
                    "no_repeat_ngram_size": 2,
                    "early_stopping": True,  # Enable for coherence
                }
            elif variation == "mt5":
                params = {
                    "max_new_tokens": 100,
                    "do_sample": True,
                    "temperature": 0.35,
                    "top_p": 0.82,
                    "top_k": 22,
                    "repetition_penalty": 1.45,
                    "no_repeat_ngram_size": 4,
                    "early_stopping": True,
                }
            else:  # default aragpt2 - BEST QUALITY
                params = {
                    "max_new_tokens": 130,  # Longer for primary
                    "do_sample": True,
                    "temperature": 0.42,
                    "top_p": 0.86,
                    "top_k": 28,
                    "repetition_penalty": 1.55,
                    "no_repeat_ngram_size": 3,
                    "early_stopping": True,
                }
            
            params["pad_token_id"] = self.aragpt2_generator.tokenizer.pad_token_id
            
            result = self.aragpt2_generator(text_prompt, **params)
            generated = result[0]["generated_text"]
            cleaned = self.clean_generated_text(generated, text_prompt)
            return cleaned
        except Exception as e:
            print(f"⚠️ Error in generation ({variation}): {e}")
            return ""

    def create_gpt2_variation(self, base_text: str):
        """Create GPT2-like variation from base text - IMPROVED for coherence."""
        if not base_text or len(base_text.split()) < 10:
            return ""
        
        sentences = [s.strip() for s in base_text.split('.') if s.strip()]
        if len(sentences) < 2:
            return ""
        
        # Take 2-3 sentences and make minimal, coherent changes
        selected = sentences[:min(3, len(sentences))]
        
        # Simple, coherent variations
        variations = []
        for i, sent in enumerate(selected):
            if i == 0:
                variations.append(sent)  # Keep first sentence mostly intact
            else:
                # Minor rewording for variation
                modified = sent.replace("التي", random.choice(["التي", "التي"]))
                if random.random() > 0.6:
                    modified = "و" + " " + modified if not modified.startswith("و") else modified
                variations.append(modified)
        
        return '. '.join(variations)

    def create_mt5_variation(self, base_text: str):
        """Create mT5-like variation from base text - IMPROVED for coherence."""
        if not base_text or len(base_text.split()) < 10:
            return ""
        
        sentences = [s.strip() for s in base_text.split('.') if s.strip()]
        if len(sentences) < 2:
            return ""
        
        # Take sentences and add formal connectors
        selected = sentences[:min(3, len(sentences))]
        mt5_prefixes = ["إضافة إلى ذلك", "علاوة على ذلك", "كما أن"]
        
        variations = [selected[0]]  # First sentence unchanged
        
        for i, sent in enumerate(selected[1:], 1):
            if random.random() > 0.5 and i <= len(mt5_prefixes):
                prefix = mt5_prefixes[i-1]
                variations.append(f"{prefix}، {sent}")
            else:
                variations.append(sent)
        
        return '. '.join(variations)

    def generate_all_models(self, prompt: str):
        """
        Generate from all three "models" by using AraGPT2 with variations.
        IMPROVED: Better fallback strategy
        """
        outputs = {
            "aragpt2": "",
            "gpt2": "",
            "mt5": ""
        }

        # Generate base from AraGPT2 (primary) - BEST QUALITY
        aragpt2_output = self.generate_aragpt2(prompt, variation="default")
        outputs["aragpt2"] = aragpt2_output

        if aragpt2_output and len(aragpt2_output.split()) >= 10:
            # If primary is good, create variations from it
            # This ensures coherence across all "models"
            gpt2_output = self.create_gpt2_variation(aragpt2_output)
            mt5_output = self.create_mt5_variation(aragpt2_output)
            
            outputs["gpt2"] = gpt2_output if gpt2_output else ""
            outputs["mt5"] = mt5_output if mt5_output else ""
        else:
            # If primary failed, try generating variations directly
            outputs["gpt2"] = self.generate_aragpt2(prompt, variation="gpt2")
            outputs["mt5"] = self.generate_aragpt2(prompt, variation="mt5")

        return outputs